import contextlib
import copy
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'evals')]
import check_research_output as checker
import dcf
from market_path import analyze
from report_contract import bind_report, fact_display, validate_packet, verdict_labels, valuation_display
from run_golden import packet, write_case


def config(**extra):
    base = {'cash_flow_type': 'FCFF', 'wacc': .1, 'terminal_g': 0, 'shares': 10, 'net_debt': 0,
            'scenarios': [{'name': 'base', 'prob': 1, 'fcf': [100] * 5}]}
    return dict(base, **extra)


def output(cfg):
    log = io.StringIO()
    with contextlib.redirect_stdout(log): dcf.run(cfg)
    return log.getvalue()


class CurrencyTests(unittest.TestCase):
    hk = dict(price=80, currency='CNY', price_currency='HKD', fx_to_reporting=.9)

    def test_price_needs_declared_currencies(self):
        for extra in ({'price': 80}, {'price': 80, 'currency': 'CNY'},
                      {'price': 80, 'currency': 'CNY', 'price_currency': 'HKD'},
                      {'price': 80, 'currency': 'RMB yuan', 'price_currency': 'HKD', 'fx_to_reporting': .9},
                      {'price': 80, 'currency': 'CNY', 'price_currency': 'CNY', 'fx_to_reporting': .9}):
            with self.subTest(extra=extra), self.assertRaises(ValueError): dcf.validate_config(config(**extra))
        dcf.validate_config(config())  # no price, nothing to mix up

    def test_price_is_converted_everywhere(self):
        blocks = dict(range_low=90, range_high=110, pvgo={'earnings_ps': 5, 'r': .1, 'price': 80},
                      epv={'normalized_earnings': 100, 'coc': .1, 'shares': 10, 'asset_value': 500, 'price': 80},
                      reverse={'interim_fcf': [100] * 5, 'steady_margins': [.2], 'base_revenue': 400})
        native = config(price=72, currency='CNY', price_currency='CNY', **copy.deepcopy(blocks))
        for block in ('pvgo', 'epv'): native[block]['price'] = 72
        foreign = output(config(**self.hk, **blocks))
        self.assertIn('= 72.0000 CNY', foreign)
        self.assertIn('111.1 HKD', foreign)  # 100 CNY fair value / 0.9
        for line in output(native).splitlines():
            if '概率加权公允价值' not in line: self.assertIn(line, foreign)

    def test_nested_price_cannot_differ(self):
        with self.assertRaisesRegex(ValueError, 'pvgo.price'):
            dcf.validate_config(config(**self.hk, pvgo={'earnings_ps': 5, 'r': .1, 'price': 72}))

    def test_label_uses_converted_price(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'r.md'; path.write_text('内在价值判断：合理')
            for fx, flagged in ((.9, False), (.5, True)):
                issues = []
                checker.check_report(str(path), dict(self.hk, fx_to_reporting=fx, range_low=70, range_high=75), issues, [], 'zh')
                with self.subTest(fx=fx):
                    self.assertEqual(flagged, any('LABEL' in i.code for i in issues))

    def test_statement_currency_must_match_financials(self):
        with tempfile.TemporaryDirectory() as td:
            cfg, csv = Path(td) / 'a.json', Path(td) / 'f.csv'
            cfg.write_text(json.dumps(config(**self.hk)))
            for currency, flagged in (('CNY', False), ('HKD', True)):
                csv.write_text(f'period,currency,revenue\nFY2025,{currency},100\n')
                args = type('A', (), dict(report=None, assumptions=str(cfg), financials=str(csv), industry=None,
                                          language='zh', json=True, strict=False))
                log = io.StringIO()
                with contextlib.redirect_stdout(log): checker.run(args)
                with self.subTest(currency=currency):
                    self.assertEqual(flagged, 'VALUATION_FINANCIALS_CURRENCY_MISMATCH' in log.getvalue())

    def hk_packet(self):
        p = packet(); m = p['manifest']
        m.update(price=20, market_cap=200, price_currency='HKD', fx_to_reporting=.5,
                 fx_timestamp=m['price_timestamp'], fx_source_id='s1')
        p['valuations'][0]['inputs'].update(price=20, price_currency='HKD', fx_to_reporting=.5)
        p['market_path'].update(currency='HKD', consensus_currency='USD')
        return p

    def test_packet_converts_and_binds_quote_currency(self):
        with tempfile.TemporaryDirectory() as td:
            p = self.hk_packet(); args = write_case(td, p)
            validate_packet(p, td, args.report)  # 20 HKD x 0.5 = 10 USD against a value of 10: fairly valued
            self.assertIn('20.0 HKD', valuation_display(p['valuations'][0], p['manifest']))

    def test_bound_figures_keep_full_precision_and_readable_form(self):
        sources = {'s1': {'url': 'https://example.com/10q', 'name': 'Form 10-Q'}, 's2': {'url': 'https://example.com/b'}}
        fact = {'value': 1381986, 'unit': 'million CNY', 'source_id': 's1'}
        self.assertEqual('1,381,986 million CNY ([Form 10-Q](https://example.com/10q))', fact_display(fact, sources))
        self.assertTrue(fact_display(dict(fact, value=115844.55, source_id='s2'), sources)
                        .startswith('115,844.55 million CNY ([s2]('))
        m = {'currency': 'USD', 'price_currency': 'USD', 'language': 'en'}
        for value, shown in ((111.6472, '111.6'), (5.234, '5.23'), (0.12345, '0.1235')):
            self.assertEqual(f'DCF: {shown} USD per share', valuation_display({'method': 'dcf', 'per_share': value}, m))

    def test_english_decision_line_reads_as_words(self):
        p = packet(); p['manifest']['language'] = 'en'
        line = bind_report('{{decision}}', p).split('\n')[0]
        self.assertIn('Investment action: wait and see', line)
        self.assertIn('trading direction: cannot be determined', line)

    def test_binding_errors_say_what_to_fix(self):
        p = packet(); p['valuations'][0]['per_share'] = 12
        with self.assertRaisesRegex(ValueError, r'dcf per_share is 12, recomputed 10\.0000'): validate_packet(p, '.')
        with tempfile.TemporaryDirectory() as td:
            p = packet(); args = write_case(td, p)
            p['facts'] += [dict(p['facts'][0], id=i, value=v) for i, v in (('f2', 7), ('f3', 8))]
            with self.assertRaisesRegex(ValueError, 'f2, f3'): validate_packet(p, td, args.report)

    def test_json_output_gives_the_weighted_value(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'c.json'
            path.write_text(json.dumps(config(scenarios=[{'name': 'a', 'prob': .25, 'fcf': [100] * 5},
                                                         {'name': 'b', 'prob': .75, 'fcf': [200] * 5}])))
            out = subprocess.run([sys.executable, str(ROOT / 'scripts/dcf.py'), '--config', str(path), '--json'],
                                 capture_output=True, text=True, check=True).stdout
        self.assertAlmostEqual(175, json.loads(out)['weighted_per_share'])

    def test_packet_rejects_inconsistent_quote_data(self):
        edits = [lambda p: p['manifest'].pop('price_currency'),
                 lambda p: p['manifest'].pop('fx_to_reporting'),
                 lambda p: p['manifest'].update(fx_source_id='unknown'),
                 lambda p: p['manifest'].update(fx_timestamp='2026-06-01T00:00:00Z'),
                 lambda p: p['valuations'][0]['inputs'].update(price=10),
                 lambda p: p['valuations'][0]['inputs'].update(fx_to_reporting=.6),
                 lambda p: p['market_path'].update(currency='USD'),
                 lambda p: p['market_path'].update(consensus_currency='EUR')]
        for i, edit in enumerate(edits):
            p = self.hk_packet(); edit(p)
            with self.subTest(edit=i), self.assertRaises((ValueError, KeyError)): validate_packet(p, '.')

    def test_consensus_may_follow_statement_currency(self):
        row = {'metric': 'eps', 'fiscal_period': 'FY2026', 'provider': 'x', 'basis': 'IFRS', 'currency': 'CNY', 'value': 1,
               'published_at': '2026-01-01T00:00:00Z', 'captured_at': '2026-01-01T00:00:00Z', 'source_url': 'https://example.com/'}
        path = dict(packet()['market_path'], currency='HKD', consensus=[row])
        with self.assertRaisesRegex(ValueError, 'consensus currency'): analyze(path)
        analyze(dict(path, consensus_currency='CNY'))


class VerdictTests(unittest.TestCase):
    def test_verdict_is_read_after_the_marker(self):
        cases = {
            '内在价值判断：合理（略高于区间上限）。未来方向：中性': ['合理'],
            '合理价值区间 50–60｜内在价值判断：显著高估': ['显著高估'],
            '内在价值判断：高于合理价值区间，高估': ['高估'],
            '内在价值判断：合理，未到高估': ['合理'],
            '内在价值判断：合理至高估': ['高估', '合理'],
            '**Intrinsic value view: Fairly valued** | fair value range $5-6': ['合理'],
            'Intrinsic value: significantly overvalued versus our fair value range': ['显著高估'],
            'Intrinsic value view: Overvalued relative to fair value': ['高估'],
            'Intrinsic value view: Fair value': ['合理'],
            '内在价值判断：未高估，合理': ['合理'],
            '内在价值判断：由低估上调至合理': ['合理'],
            '内在价值判断：从显著高估下调为高估': ['高估'],
            'Intrinsic value: not overvalued; fairly valued': ['合理'],
            'Intrinsic value view: upgraded from undervalued to fairly valued': ['合理'],
            '内在价值判断：并非低估': None,
            '| 内在价值判断 | 低估 | 价格低于合理区间 |\n': None,
        }
        for text, want in cases.items():
            with self.subTest(text=text): self.assertEqual([want] if want else [], verdict_labels(text))

    def test_table_verdicts_and_history(self):
        head = '| 项目 | 上次 | 本次 |\n|---|---|---|\n'
        self.assertEqual([['合理']], verdict_labels(head + '| 内在价值判断 | 低估 | 合理 |\n'))
        self.assertEqual([['低估']], verdict_labels('| 内在价值判断 | 动作 |\n|---|---|\n| 低估 | 观望 |\n'))
        self.assertEqual([], verdict_labels('上次内在价值判断：低估'))

    def flagged(self, body):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'r.md'; path.write_text(body); issues = []
            checker.check_report(str(path), {'price': 10, 'currency': 'USD', 'price_currency': 'USD',
                                             'range_low': 9, 'range_high': 11}, issues, [], 'zh')
            return any('LABEL' in i.code for i in issues)

    def test_every_stated_verdict_must_match(self):
        self.assertFalse(self.flagged('内在价值判断：合理\n\n内在价值判断：合理，低于目标'))
        self.assertFalse(self.flagged('内在价值判断为合理'))
        self.assertTrue(self.flagged('内在价值判断：合理\n\n内在价值判断：显著高估'))
        self.assertTrue(self.flagged('合理价值区间 9–11。没有结论。'))

    def test_packet_rejects_second_contradicting_verdict(self):
        import hashlib
        for line, listings, ok in (('内在价值判断：显著高估', False, False), ('内在价值判断：合理', False, True),
                                   ('H股内在价值判断：低估', False, False)):
            with self.subTest(line=line), tempfile.TemporaryDirectory() as td:
                p = packet(); args = write_case(td, p)
                path = Path(args.report); path.write_text(path.read_text() + '\n' + line + '\n')
                p['report_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
                if ok: validate_packet(p, td, args.report)
                else:
                    with self.assertRaisesRegex(ValueError, 'verdict'): validate_packet(p, td, args.report)
        self.assertEqual([], verdict_labels('H股内在价值判断：低估', qualified=True))


class MisfireTests(unittest.TestCase):
    def codes(self, body, industry='media-gaming'):
        issues = []; checker.check_industry_requirements(body, [industry], 'r.md', issues)
        return [(i.severity, i.code) for i in issues]

    def table(self, *rows, header='| KPI | Value | Source |'):
        return '\n'.join([header, '|---|---|---|', *rows]) + '\n'

    def test_latin_terms_match_whole_words(self):
        for text, terms, hit in (('Contact centre', ['tac'], False), ('TAC / revenue', ['tac'], True), ('minimum', ['nim'], False),
                                 ('NIMs', ['nim'], True), ('月活MAU', ['mau'], True), ('Content amortisation', ['content amortization'], True),
                                 ('sell through', ['sell-through'], True), ('deposits', ['pos'], False), ('said', ['ai'], False)):
            with self.subTest(text=text): self.assertEqual(hit, checker.has_term(text, terms))

    def test_source_list_cannot_satisfy_a_kpi(self):
        audience = self.table('| MAU | 1,449m | filing |')
        cited = '### Sources and timestamps\n\n' + self.table('| Revenue share rules | example.com | 2026 |')
        self.assertEqual([('P1', 'REPORT_INDUSTRY_KPI_MISSING')], self.codes(audience + '\n' + cited))
        self.assertEqual([('P1', 'REPORT_INDUSTRY_KPI_MISSING')],
                         self.codes(audience + '\n' + self.table('| Games | 5 | content amortization note |')))
        self.assertEqual([], self.codes(audience + '\n' + self.table('| Content amortisation | 5 | filing |')))

    def test_sections_after_the_source_list_still_count(self):
        body = '## 来源清单\n\n### 财报\n\n## 3. 业务\n\n' + self.table('| MAU | 1 | x |', '| 内容摊销 | 2 | x |')
        self.assertEqual([], self.codes(body))

    def test_missing_kpi_needs_a_reason(self):
        audience = '| MAU | 1,449m | filing |'
        for row, want in (('| Content amortisation | Not obtained | - |', [('P2', 'REPORT_INDUSTRY_KPI_NOT_OBTAINED')]),
                          ('| Content amortisation | Not disclosed | - |', []),
                          ('| Content amortisation | Not obtained | Annual report note could not be opened |', [])):
            with self.subTest(row=row): self.assertEqual(want, self.codes(self.table(audience, row)))

    def fcf(self, header, *cells):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'f.csv'
            path.write_text('period,revenue,cfo,capex,fcf' + header + '\nFY2025,751.8,303.1,88.3,182.6' + ''.join(',' + c for c in cells) + '\n')
            issues = []; checker.check_financials(str(path), issues)
            return [i.code for i in issues if i.code.startswith('FCF')]

    def test_company_fcf_definition_must_still_reconcile(self):
        extra = ',fcf_other_deductions,fcf_definition'
        self.assertEqual(['FCF_RECONCILIATION_MISMATCH'], self.fcf(''))
        self.assertEqual([], self.fcf(extra, '32.2', 'less media content and lease payments'))
        self.assertEqual(['FCF_RECONCILIATION_MISMATCH'], self.fcf(extra, '10', 'less media content'))
        self.assertEqual(['FCF_DEFINITION_MISSING'], self.fcf(extra, '32.2', ''))


class RateCheckTests(unittest.TestCase):
    def test_label_change_and_growth_cap_are_reported(self):
        cfg = config(price=80, currency='CNY', price_currency='CNY', terminal_g=.02,
                     rate_check={'alternative': .07, 'basis': 'HKD range converted to CNY', 'risk_free': .015})
        text = output(cfg)
        for words in ('折现率对照', '超过 1pp', '标签改变', '高于同币种无风险利率'): self.assertIn(words, text)
        cfg['rate_check'] = {'alternative': .101, 'basis': 'same', 'risk_free': .03}
        self.assertNotIn('⚠ ', output(cfg).split('折现率对照')[1])

    def test_invalid_block_is_rejected(self):
        for check in ({'basis': 'x'}, {'alternative': .09}, {'alternative': 0, 'basis': 'x'}):
            with self.subTest(check=check), self.assertRaises(ValueError): dcf.validate_config(config(rate_check=check))


if __name__ == '__main__':
    unittest.main()
