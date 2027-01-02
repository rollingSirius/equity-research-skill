import argparse
import contextlib
import copy
import csv
import hashlib
import io
import importlib.util
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/'scripts'), str(ROOT/'evals')]
import dcf
import check_research_output as checker
from research_common import read_json
from financial_periods import period_key, normalize_ytd
from industry_valuation import calculate, compare_listings
from market_path import analyze
from forecast_ledger import append, read_ledger, score
from research_delivery import checkpoint, status, check_pdf, sha
from report_contract import bind_report, report_problems, validate_packet
from run_golden import packet, write_case


class ValuationTests(unittest.TestCase):
    def base(self):
        return packet()['valuations'][0]['inputs']

    def test_constant_fcf_perpetuity(self):
        result = dcf.dcf_value({'fcf': [10]*5}, .1, 0, 10, 20)
        self.assertAlmostEqual(100, result['ev'])
        self.assertAlmostEqual(8, result['per_share'])

    def test_fcfe_does_not_subtract_debt(self):
        self.assertAlmostEqual(10, dcf.dcf_value({'fcf': [10]*5}, .1, 0, 10, 20, 'FCFE')['per_share'])
        cfg = self.base(); cfg.update(cash_flow_type='FCFE', cost_of_equity=.1)
        del cfg['wacc']
        with contextlib.redirect_stdout(io.StringIO()): result = dcf.run(cfg)
        self.assertAlmostEqual(10, result['base']['per_share'])

    def test_dilution_includes_fade(self):
        r = dcf.dcf_value({'fcf': [10]*5, 'fade_years': 5, 'annual_dilution': .02}, .1, .02, 1, 0)
        self.assertAlmostEqual(1.02**10, r['shares_end'])

    def test_buybacks_do_not_shrink_share_count(self):
        scenario = {'fcf': [10]*5, 'fade_years': 5, 'annual_dilution': -.03}
        flat = dict(scenario, annual_dilution=0)
        self.assertEqual(dcf.dcf_value(flat, .1, .02, 1, 0), dcf.dcf_value(scenario, .1, .02, 1, 0))

    def test_reverse_roundtrip_and_year(self):
        r = dcf.dcf_value({'fcf': [10]*5}, .1, .03, 1, 0)
        reverse = dcf.reverse_dcf(r['per_share'], 1, 0, .1, .03, [10]*5, [.1], 100)
        self.assertAlmostEqual(10.3, reverse['fcf_required'])
        self.assertEqual(6, reverse['steady_year'])
        self.assertAlmostEqual(1.03**(1/6)-1, reverse['rows'][0]['implied_cagr'])

    def test_reverse_with_share_count_change_is_disclosed(self):
        for dilution, disclosed in ((0, False), (-.01, False), (.02, True)):
            cfg = self.base(); cfg['reverse'] = {'interim_fcf': [10]*5, 'steady_margins': [.1]}
            cfg['scenarios'][0]['annual_dilution'] = dilution
            out = io.StringIO()
            with self.subTest(dilution=dilution), contextlib.redirect_stdout(out):
                dcf.run(cfg)
            self.assertEqual(disclosed, '不含稀释计算' in out.getvalue())

    def test_asset_series_accepts_yearly_net_debt_and_cash(self):
        for row in (['FY', 10, 40], ['FY', 10, 40, 5], ['FY', 10, 40, None, 2]):
            cfg = self.base(); cfg['epv'] = {'normalized_earnings': 10, 'coc': .1, 'shares': 10, 'asset_series': [row]}
            dcf.validate_config(cfg)
        for row in (['FY', 10], ['FY', 10, 40, 'x'], ['FY', 10, 40, 1, 2, 3]):
            cfg['epv']['asset_series'] = [row]
            with self.subTest(row=row), self.assertRaises(ValueError): dcf.validate_config(cfg)

    def test_invalid_probabilities_rejected(self):
        for probs in ((-.2, 1, .2), (.3, .3, .3), (float('nan'), .5, .5)):
            cfg = self.base()
            for s, p in zip(cfg['scenarios'], probs): s['prob'] = p
            with self.subTest(probs=probs), self.assertRaises(ValueError): dcf.run(cfg)

    def test_empty_drivers_rejected_by_both(self):
        cfg = self.base()
        cfg['scenarios'][0].pop('fcf')
        cfg['scenarios'][0].update(revenue=[], fcf_margin=[])
        with self.assertRaises(ValueError): dcf.validate_config(cfg)
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/'config.json'; path.write_text(json.dumps(cfg))
            issues = []; checker.check_assumptions(str(path), issues)
            self.assertTrue(any(i.severity=='P0' for i in issues))

    def test_nonfinite_bool_and_duplicates_rejected(self):
        for value in (True, float('inf'), float('nan'), '10'):
            cfg = self.base(); cfg['shares'] = value
            with self.subTest(value=value), self.assertRaises(ValueError): dcf.validate_config(cfg)
        cfg = self.base(); cfg['scenarios'][1]['name'] = 'bear'
        with self.assertRaises(ValueError): dcf.validate_config(cfg)

    def test_missing_cashflow_basis_rejected(self):
        cfg = self.base(); del cfg['cash_flow_type']
        with self.assertRaises(ValueError): dcf.validate_config(cfg)

    def test_negative_terminal_not_silently_capitalized(self):
        with self.assertRaises(ValueError): dcf.dcf_value({'fcf': [-1]}, .1, 0, 1, 0)
        cfg = self.base(); cfg['scenarios'][0]['fcf'] = [-1]
        with self.assertRaises(ValueError): dcf.validate_config(cfg)

    def test_conflicting_drivers_rejected(self):
        cfg = self.base(); cfg['scenarios'][0]['fcf_margin'] = []
        with self.assertRaises(ValueError): dcf.validate_config(cfg)

    def test_listing_fx_and_adr_ratios(self):
        listings = [{'symbol':'A','currency':'CNY','price':70,'fx_to_reporting':.14,'underlying_shares_per_security':1},
                    {'symbol':'ADR','currency':'USD','price':20,'fx_to_reporting':1,'underlying_shares_per_security':2}]
        rows = compare_listings(listings, 10)
        self.assertAlmostEqual(10/.14, rows[0]['fair_value_local'])
        self.assertAlmostEqual(-.02, rows[0]['premium_to_second'])
        self.assertAlmostEqual(20, rows[1]['fair_value_local'])
        listings[1]['underlying_shares_per_security'] = 0
        with self.assertRaises(ValueError): compare_listings(listings, 10)

    def test_industry_known_values(self):
        rim = calculate({'method': 'residual_income', 'shares': 10, 'book_equity': 100, 'cost_of_equity': .1,
                         'net_income': [10]*5, 'dividends': [10]*5})
        self.assertAlmostEqual(10, rim['per_share'])
        ddm = calculate({'method': 'ddm', 'shares': 10, 'cost_of_equity': .1, 'dividends': [10]*5, 'terminal_g': 0})
        self.assertAlmostEqual(10, ddm['per_share'])
        sotp = calculate({'method': 'sotp', 'shares': 10, 'unallocated_debt': 5,
                          'components': [{'id':'a', 'basis':'enterprise', 'value':150, 'net_debt':50, 'ownership':.5, 'fx_to_reporting':2}]})
        self.assertAlmostEqual(9.5, sotp['per_share'])
        nav = calculate({'method': 'nav', 'shares': 10, 'components': [{'id':'a','basis':'equity','value':100}]})
        self.assertAlmostEqual(10, nav['per_share'])

    def test_rnpv_costs_use_reach_not_success_probability(self):
        result = calculate({'method':'rnpv', 'shares':1, 'assets':[{'id':'a','discount_rate':.1,'success_probability':.5,
                             'success_cashflows':[110], 'development_costs':[11], 'cost_probabilities':[1]}]})
        self.assertAlmostEqual(40, result['per_share'])

    def test_industry_invalid_inputs(self):
        for c in [dict(method='ddm', shares=1, dividends=[1], cost_of_equity=.02, terminal_g=.03),
                  dict(method='nav', shares=1, components=[]),
                  dict(method='multiple', shares=1, metric=1, multiple=10, metric_name='EPS', basis='unspecified')]:
            with self.subTest(c=c), self.assertRaises(ValueError): calculate(c)


class FinancialTests(unittest.TestCase):
    def check_csv(self, text):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)/'financials.csv'; p.write_text(text)
            issues = []; checker.check_financials(str(p), issues)
            return issues

    def test_annual_yoy(self):
        issues = self.check_csv('period,revenue,revenue_yoy\n2023,100,\n2024,110,10%\n2025,121,10%\n2026,133.1,10%\n2027,146.41,10%\n')
        self.assertNotIn('REVENUE_YOY_MISMATCH', [i.code for i in issues])

    def test_quarter_yoy_does_not_use_fourth_row(self):
        issues = self.check_csv('period,revenue,revenue_yoy\n2024Q1,100,\n2025Q1,110,10%\n')
        self.assertNotIn('REVENUE_YOY_MISMATCH', [i.code for i in issues])
        self.assertIn('FINANCIAL_PERIOD_GAP', [i.code for i in issues])

    def test_period_validation(self):
        for periods in ('2025Q1\n2025Q1', '2025Q2\n2025Q1', 'Q1\nQ2'):
            data = 'period,revenue\n' + '\n'.join(p+',100' for p in periods.splitlines())
            self.assertIn('FINANCIAL_PERIOD_INVALID', [i.code for i in self.check_csv(data)])

    def test_half_year_and_ttm_yoy(self):
        for suffix in ('H1', 'TTM4'):
            self.assertNotIn('REVENUE_YOY_MISMATCH', [i.code for i in self.check_csv(f'period,revenue,revenue_yoy\n2024{suffix},100,\n2025{suffix},110,10%\n')])

    def test_cumulative_conversion_bridge(self):
        rows = [{'period':'2025YTD1','cfo':'10','total_assets':'200'}, {'period':'2025YTD2','cfo':'25','total_assets':'220'}]
        result, bridge = normalize_ytd(rows, ['cfo'])
        self.assertEqual(15, result[1]['cfo']); self.assertEqual('220', result[1]['total_assets'])
        self.assertEqual(['2025YTD2','2025YTD1'], bridge[1]['source_periods'])
        with self.assertRaises(ValueError): normalize_ytd([rows[1]], ['cfo'])

    def test_missing_forensic_data_is_not_pass(self):
        issues = self.check_csv('period,revenue\n2024,100\n2025,110\n')
        self.assertTrue(any('not_checked' in i.message and i.severity=='P2' for i in issues))

    def test_quarters_not_used_for_annual_forensics(self):
        issues = self.check_csv('period,revenue,net_income,cfo,total_assets\n2025Q1,100,30,0,100\n2025Q2,100,30,0,100\n')
        self.assertNotIn('FORENSIC_HIGH_ACCRUALS', [i.code for i in issues])
        self.assertIn('FORENSIC_PERIOD_NOT_CHECKED', [i.code for i in issues])

    def test_numbers_and_chinese_aliases(self):
        self.assertEqual(-1200, checker.parse_number('(1,200)'))
        self.assertEqual(1e6, checker.parse_number('1e6'))
        self.assertIsNone(checker.parse_number('USD 100 stale'))
        issues = self.check_csv('期间,收入,净利润,稀释股数,每股收益\n2025,100,10,2,99\n')
        self.assertIn('EPS_RECONCILIATION_MISMATCH', [i.code for i in issues])


class ContractTests(unittest.TestCase):
    def test_empty_table_and_veto_are_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            report, _, _ = checker.write_demo_files(td)
            p = Path(report)
            p.write_text(p.read_text().replace('| 110% | 100 | 35% |','').replace('投资动作：观望','财报可信度：D｜投资动作：买入'))
            issues = []; checker.check_report(str(p), None, issues, ['saas'], 'zh')
            codes = [i.code for i in issues]
            self.assertIn('REPORT_EMPTY_TABLE', codes)
            self.assertIn('REPORT_CREDIBILITY_VETO', codes)
            self.assertIn('REPORT_INDUSTRY_KPI_MISSING', codes)

    def test_blank_cells_only_allowed_in_summary_rows(self):
        head = '| Scenario | Probability | Value |\n|---|---|---|\n'
        for row, flagged in (('| **Weighted** | | **$10** |', False), ('| Base | | $10 |', True),
                             ('| **Weighted** | | |', True), ('| Base | 50% |', True)):
            codes = [code for code, _ in report_problems(head + row + '\n')]
            with self.subTest(row=row): self.assertEqual(flagged, 'REPORT_EMPTY_TABLE' in codes)

    def test_credibility_veto_understands_negation(self):
        for action, flagged in (('观望；持有者持有，不加仓', False), ('Wait and see; hold without adding', False),
                                ('Wait; do not buy', False), ('Wait for the buyback', False),
                                ('观望，回调后加仓', True), ('Accumulate', True), ('Do not add now; buy below $90', True)):
            codes = [code for code, _ in report_problems(f'财报可信度：C｜投资动作：{action}')]
            with self.subTest(action=action): self.assertEqual(flagged, 'REPORT_CREDIBILITY_VETO' in codes)

    def test_sample_reports_pass(self):
        for path in sorted((ROOT/'Example').glob('*.md')):
            issues = []; checker.check_report(str(path), None, issues, ['auto'], 'auto')
            with self.subTest(path=path.name): self.assertEqual([], [i.code for i in issues])

    def test_english_bound_label_is_recognized(self):
        p = packet(); p['manifest']['language'] = 'en'
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/'r.md'; path.write_text(bind_report('{{decision}}', p))
            for high, flagged in ((11, False), (5, True)):
                issues = []; checker.check_report(str(path), {'price': 10, 'currency': 'USD', 'price_currency': 'USD', 'range_low': 4, 'range_high': high}, issues, [], 'en')
                self.assertEqual(flagged, any('LABEL' in i.code for i in issues), [i.code for i in issues])

    def test_bound_packet_and_recomputed_values(self):
        with tempfile.TemporaryDirectory() as td:
            p = packet(); args = write_case(td, p)
            self.assertEqual('verified', validate_packet(p, td, args.report)['status'])
            p['valuations'][0]['per_share'] = 999
            with self.assertRaises(ValueError): validate_packet(p, td, args.report)

    def test_future_sources_and_stale_prices(self):
        for mutation in ('source', 'price'):
            p = packet()
            if mutation == 'source': p['sources'][0]['published_at'] = '2027-01-01T00:00:00Z'
            else: p['manifest']['price_timestamp'] = '2025-01-01T00:00:00Z'
            with self.subTest(mutation=mutation), self.assertRaises(ValueError): validate_packet(p, '.')

    def test_missing_evidence_and_forged_action(self):
        p = packet(); p['decision'].update(credibility='D', action='buy')
        with self.assertRaises(ValueError): validate_packet(p, '.')
        p = packet(); p['claims'][0]['fact_ids'] = ['missing']
        with self.assertRaises(ValueError): validate_packet(p, '.')
        with tempfile.TemporaryDirectory() as td:
            p = packet(); args = write_case(td, p)
            path = Path(args.report); path.write_text(path.read_text().replace('投资动作：观望', '投资动作：买入'))
            p['report_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
            with self.assertRaises(ValueError): validate_packet(p, td, args.report)

    def test_two_applicable_methods_required(self):
        p = packet('banks'); p['valuations'][0]['method'] = 'dcf'
        with self.assertRaises(ValueError): validate_packet(p, '.')
        p = packet(); p['valuations'] = p['valuations'][:1]
        with self.assertRaises(ValueError): validate_packet(p, '.')

    def test_bank_has_no_universal_dcf_requirement(self):
        p = packet('banks')
        with tempfile.TemporaryDirectory() as td:
            args = write_case(td, p)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(0, checker.run(args))

    def test_bank_requires_alternative_checks(self):
        p = packet('banks'); p['checks'] = [c for c in p['checks'] if c['id']!='industry_risks']
        with self.assertRaises(ValueError): validate_packet(p, '.')

    def test_packet_only_gate_calibrates_label(self):
        p = packet(); p['decision']['intrinsic_value'] = 'undervalued'
        with self.assertRaises(ValueError): validate_packet(p, '.')

    def test_forged_credibility_even_with_fresh_hash(self):
        with tempfile.TemporaryDirectory() as td:
            p = packet(); args = write_case(td, p)
            path = Path(args.report); path.write_text(path.read_text().replace('财报可信度：B','财报可信度：A'))
            p['report_sha256'] = sha(path)
            with self.assertRaises(ValueError): validate_packet(p, td, args.report)

    def test_financial_fact_mismatch_blocks_delivery(self):
        with tempfile.TemporaryDirectory() as td:
            p = packet(); p['facts'][0]['value'] = 999
            args = write_case(td, p)
            with contextlib.redirect_stdout(io.StringIO()) as log: result = checker.run(args)
            self.assertEqual(1, result)
            self.assertIn('FACT_FINANCIAL_MISMATCH', log.getvalue())

    def test_packet_supplies_industry_when_cli_omits_it(self):
        with tempfile.TemporaryDirectory() as td:
            args = write_case(td, packet('banks')); args.industry = None
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(0, checker.run(args))
            args.industry = ['saas']
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(1, checker.run(args))

    def test_duplicate_forecasts_and_market_identity(self):
        p = packet(); p['forecasts'] *= 2
        with self.assertRaises(ValueError): validate_packet(p, '.')
        p = packet(); p['market_path']['ticker'] = 'DIFFERENT'
        with self.assertRaises(ValueError): validate_packet(p, '.')

    def test_partial_checks_block_full_delivery(self):
        with tempfile.TemporaryDirectory() as td:
            p = packet(); p['checks'][0].update(status='not_checked', reason='Data unavailable', impact='Confidence reduced')
            args = write_case(td, p)
            with contextlib.redirect_stdout(io.StringIO()) as log: result = checker.run(args)
            self.assertEqual(1, result); self.assertIn('PACKET_PARTIAL', log.getvalue())

    def test_disclosed_risk_report_can_pass_but_missing_input_cannot(self):
        with tempfile.TemporaryDirectory() as td:
            p = packet(); p['decision'].update(credibility='C', action='avoid')
            p['claims'][0]['text'] = '合成公司的收入保持稳定。'
            p['risk_responses'] = [dict(code='FORENSIC_HIGH_ACCRUALS', interpretation=p['claims'][0]['text'],
                                        action_impact='由于缺少市场路径数据，等待观察，不输出精确交易概率。')]
            args = write_case(td, p)
            from unittest.mock import patch
            def flag(path, issues, industry, mode=None):
                checker.add(issues, 'P1', 'FORENSIC_HIGH_ACCRUALS', 'Risk found')
            with patch.object(checker, 'check_financials', flag), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(0, checker.run(args))
            def missing(path, issues, industry, mode=None):
                checker.add(issues, 'P2', 'FORENSIC_MSCORE_SKIPPED', 'not_checked')
            with patch.object(checker, 'check_financials', missing), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(1, checker.run(args))

    def test_language_earnings_title(self):
        self.assertEqual('en', checker.detect_report_language('# Acme FY26 Q1 Earnings Deep Dive'))


class MarketTests(unittest.TestCase):
    def test_intraday_rows_cannot_fake_daily_history(self):
        c = packet()['market_path']
        c['prices'] = [dict(timestamp=f'2026-07-21T{hour}:00:00Z', close=10, benchmark_close=100, volume=100) for hour in ('10','11')]
        with self.assertRaises(ValueError): analyze(c)

    def test_freshness_cannot_be_disabled(self):
        c = packet()['market_path']; c['max_price_age_days'] = 365
        with self.assertRaises(ValueError): analyze(c)

    def test_insufficient_data_does_not_invent_probability(self):
        r = analyze(packet()['market_path'])
        self.assertEqual('insufficient_data', r['status']); self.assertNotIn('probability', r)

    def test_market_calculation_and_lookahead(self):
        from datetime import datetime, timedelta, timezone
        c = packet()['market_path']
        start = datetime(2026, 6, 22, 20, tzinfo=timezone.utc)
        c['prices'] = [{'timestamp': (start+timedelta(days=i)).isoformat(), 'close':100+i, 'benchmark_close':100,
                        'volume':1000} for i in range(21)]
        c['price_source'] = 'https://www.nasdaq.com/'
        c['as_of'] = c['prices'][-1]['timestamp']
        c['events'] = [{'id':'earnings','name':'Earnings','date':'2026-07-20','announced_at':'2026-06-01T00:00:00Z',
                       'status':'confirmed','source_url':'https://www.sec.gov/','market_expectation':'Revenue 100',
                       'upside_trigger':'Revenue >110', 'downside_trigger':'Revenue <90'}]
        c['consensus'] = [dict(captured_at=date, published_at=date, source_url='https://www.sec.gov/', currency='USD',
                               metric='EPS', fiscal_period='FY2026', provider='Synthetic provider', basis='GAAP', value=value)
                          for date, value in [('2026-06-01T00:00:00Z',10),('2026-07-01T00:00:00Z',11)]]
        r = analyze(c)
        self.assertEqual('ready', r['status'])
        self.assertAlmostEqual(.2, r['metrics']['20d']['excess_return_pp'])
        self.assertAlmostEqual(.1, r['revisions'][0]['change_pct'])
        c['consensus'][1]['captured_at'] = '2027-01-01T00:00:00Z'
        with self.assertRaises(ValueError): analyze(c)


class LedgerAndDeliveryTests(unittest.TestCase):
    def forecast(self):
        f = packet()['forecasts'][0]
        f.update(created_at='2025-01-01T00:00:00Z', review_date='2025-02-01')
        return f

    def observation(self):
        return {'forecast_id':'forecast-1','observed_at':'2025-02-02T00:00:00Z','target_date':'2025-02-01',
                'source_url':'https://www.sec.gov/','actual':100,'unit':'million USD','attribution':'Within forecast interval'}

    def test_freeze_duplicate_and_hash_tampering(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/'ledger.jsonl'
            append(path, 'forecast', self.forecast())
            with self.assertRaises(ValueError): append(path, 'forecast', self.forecast())
            append(path, 'review', self.observation())
            self.assertEqual(2, len(read_ledger(path)))
            path.write_text(path.read_text().replace('"baseline": 100', '"baseline": 200'))
            with self.assertRaises(ValueError): read_ledger(path)

    def test_scores_and_due_date(self):
        f, o = self.forecast(), self.observation()
        self.assertEqual(0, score(f, o)['absolute_error'])
        o['observed_at'] = '2025-01-02T00:00:00Z'
        with self.assertRaises(ValueError): score(f, o)
        f.update(kind='event', probability=.8, event_definition='Approval by review date')
        o = self.observation(); o['occurred'] = True
        self.assertAlmostEqual(.04, score(f, o)['brier_score'])

    def test_valuation_is_not_scored_as_truth(self):
        f = self.forecast(); f['kind'] = 'valuation'
        self.assertEqual('market_observation_only', score(f, self.observation())['status'])

    def test_old_prediction_with_future_due_date_is_retrospective(self):
        from datetime import datetime, timedelta, timezone
        f = self.forecast(); f['review_date'] = (datetime.now(timezone.utc)+timedelta(days=30)).date().isoformat()
        with tempfile.TemporaryDirectory() as td:
            row = append(Path(td)/'ledger.jsonl', 'forecast', f)
            self.assertEqual('retrospective_import', row['evaluation']['registration'])

    def test_relative_return_benchmark_cost_and_drawdown(self):
        f = self.forecast()
        f.update(kind='relative_return', direction='up', neutral_band=.01, benchmark='INDEX', adjustment='total_return',
                 cost_bps=10, start_price=100, start_benchmark=100)
        o = self.observation()
        o.update(benchmark='INDEX', adjustment='total_return', prices=[
            {'date':'2025-01-01','close':100,'benchmark_close':100},
            {'date':'2025-01-15','close':80,'benchmark_close':100},
            {'date':'2025-02-01','close':120,'benchmark_close':110}])
        r = score(f, o)
        self.assertAlmostEqual(.099, r['net_excess_return'])
        self.assertAlmostEqual(-.2, r['long_max_adverse_excursion']); self.assertTrue(r['direction_hit'])
        o['prices'][0]['close'] = 101
        with self.assertRaises(ValueError): score(f, o)

    def test_checkpoint_detects_modified_inputs(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td)/'source.txt'; f.write_text('initial')
            checkpoint(td, 'collected', [str(f)])
            self.assertTrue(status(td)[0]['reusable'])
            f.write_text('restated')
            self.assertFalse(status(td)[0]['reusable'])

    def test_json_duplicate_and_nonfinite_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)/'bad.json'
            for text in ('{"x":1,"x":2}', '{"x":NaN}'):
                p.write_text(text)
                with self.assertRaises(ValueError): read_json(p)


@unittest.skipUnless(importlib.util.find_spec('pymupdf'), 'Optional PyMuPDF not installed')
class PdfTests(unittest.TestCase):
    def create_pdf(self, path, text='Research regression fixture'):
        import pymupdf as fitz
        with fitz.open() as doc:
            page = doc.new_page()
            page.insert_text((40, 70), text)
            doc.save(path)

    def test_pdf_requires_visual_review_and_exact_hash(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)/'report.pdf'; self.create_pdf(p)
            result = check_pdf(p, render_dir=Path(td)/'pages')
            self.assertEqual('needs_visual_review', result['status'])
            self.assertTrue(Path(result['rendered_pages'][0]).is_file())
            review = dict(pdf_sha256=sha(p), pages_reviewed=[1], tables_readable=True, fonts_readable=True, no_overlap=True)
            self.assertEqual('verified', check_pdf(p, visual_review=review)['status'])
            review['pdf_sha256'] = '0'*64
            self.assertEqual('needs_visual_review', check_pdf(p, visual_review=review)['status'])

    def test_pdf_empty_and_missing_claim_fail(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)/'blank.pdf'; self.create_pdf(p, '')
            self.assertEqual('failed', check_pdf(p)['status'])
            p = Path(td)/'other.pdf'; self.create_pdf(p)
            result = check_pdf(p, packet())
            self.assertEqual('failed', result['status'])
            self.assertIn('PDF missing claim c1', result['issues'])


if __name__ == '__main__': unittest.main()
