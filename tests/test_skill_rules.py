"""The checker enforces the written rules: action, range, earnings quality, half-year filers, Traditional Chinese."""
import contextlib
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'evals')]
import check_research_output as checker
import run_golden
from financial_periods import normalize_ytd
from report_contract import bind_report, chinese_amount, listing_display, validate_packet
from research_common import simplified

COLUMNS = ['period', 'revenue', 'receivables', 'deferred_revenue', 'net_income', 'cfo', 'total_assets']


def delivery(packet, rows=None, template=None, language='zh'):
    """Run the documented --delivery command, without --assumptions. Returns (exit code, {code: severity})."""
    original = run_golden.report_template
    if template: run_golden.report_template = lambda p: template(original(p))
    try:
        with tempfile.TemporaryDirectory() as folder:
            args = run_golden.write_case(folder, packet)
            args.assumptions, args.language = None, language
            if rows:
                with open(args.financials, encoding='utf-8', newline='') as f: data = list(csv.reader(f))
                with open(args.financials, 'w', encoding='utf-8', newline='') as f: csv.writer(f).writerows(rows(data))
            log = io.StringIO()
            with contextlib.redirect_stdout(log): code = checker.run(args)
            found = {}
            for issue in json.loads(log.getvalue()):
                found.setdefault(issue['code'], []).append(issue)
            return code, found
    finally:
        run_golden.report_template = original


def forensic(rows, mode=None):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder, 'f.csv')
        with open(path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f); writer.writerow(COLUMNS); writer.writerows(rows)
        issues = []
        checker.check_financials(str(path), issues, 'saas', mode)
        return {(i.code, i.severity): i for i in issues}


def half_years(data):
    header, body = data[0], data[1:]
    out = [header] + [r for r in body if r[0].startswith('FY')]
    for year in (2024, 2025):
        for half, end in ((1, '06-30'), (2, '12-31')):
            row = list(body[0]); row[0] = f'{year}H{half}'; row[header.index('period_end')] = f'{year}-{end}'
            out.append(row)
    return out


class DeliveryRules(unittest.TestCase):
    def test_buy_needs_an_undervalued_label(self):
        p = run_golden.packet(); p['decision']['action'] = 'buy'
        with self.assertRaisesRegex(ValueError, 'undervalued label'): validate_packet(p, '.')
        p['value_range'] = {'low': 9, 'high': 20, 'rationale': 'overlaps the methods'}
        p['manifest'].update(price=7, market_cap=70); p['valuations'][0]['inputs']['price'] = 7
        p['decision']['intrinsic_value'] = 'undervalued'
        validate_packet(p, '.')

    def test_each_listing_needs_its_own_label_to_buy(self):
        p = run_golden.packet()
        when = p['manifest']['price_timestamp']
        p['listings'] = [dict(symbol=s, currency='USD', price=price, fx_to_reporting=1, underlying_shares_per_security=1,
                              source_id='s1', action=action, action_reason='reason', price_timestamp=when, fx_timestamp=when)
                         for s, price, action in (('A', 10, 'wait'), ('H', 6, 'buy'))]
        validate_packet(p, '.')
        p['listings'][0]['action'] = 'buy'
        with self.assertRaisesRegex(ValueError, 'A: action buy'): validate_packet(p, '.')

    def test_value_range_must_overlap_the_methods(self):
        p = run_golden.packet(); p['value_range'] = {'low': 30, 'high': 40, 'rationale': 'unrelated'}
        with self.assertRaisesRegex(ValueError, 'none of the span'): validate_packet(p, '.')

    def test_dcf_quality_is_checked_without_an_assumptions_file(self):
        p = run_golden.packet(); scenarios = p['valuations'][0]['inputs']['scenarios']
        scenarios[0].update(prob=.1, evidence_strength='强'); scenarios[1]['prob'] = .7
        code, found = delivery(p)
        self.assertEqual(1, code); self.assertIn('DCF_STRONG_EVIDENCE_LOW_PROBABILITY', found)

    def test_terminal_growth_above_risk_free_blocks_delivery(self):
        p = run_golden.packet(); inputs = p['valuations'][0]['inputs']
        inputs['rate_check'] = {'alternative': .11, 'basis': 'test', 'risk_free': -.01}
        code, found = delivery(p)
        self.assertEqual(1, code); self.assertIn('DCF_TERMINAL_G_ABOVE_RISK_FREE', found)

    def test_half_year_filer(self):
        p = run_golden.packet()
        code, found = delivery(p, half_years)
        self.assertEqual(1, code); self.assertIn('COVERAGE_INSUFFICIENT', found)
        p = run_golden.packet(); p['manifest']['interim_frequency'] = 'half-year'
        self.assertEqual(0, delivery(p, half_years)[0])

    def test_grade_b_may_explain_mild_flags_only(self):
        def receivables(value, cfo='12'):
            def change(data):
                h = data[0]
                for row in data[1:]:
                    if row[0] == 'FY2025':
                        row[h.index('receivables')] = value; row[h.index('cfo')] = cfo
                        row[h.index('fcf')] = str(float(cfo) - 2)
                return data
            return change
        def case(rows, code='FORENSIC_DSO_DIVERGENCE', answer=True):
            p = run_golden.packet()
            if answer:
                p['risk_responses'] = [dict(code=code, interpretation=p['claims'][0]['text'],
                                            action_impact='由于缺少市场路径数据，等待观察，不输出精确交易概率。')]
            return delivery(p, rows)
        self.assertEqual(1, case(receivables('12'), answer=False)[0])
        code, found = case(receivables('12'))
        self.assertEqual(0, code); self.assertEqual('P3', found['FORENSIC_DSO_DIVERGENCE'][0]['severity'])
        code, found = case(receivables('40'), 'FORENSIC_MSCORE_FLAG')  # M-Score breach needs grade C
        self.assertEqual(1, code); self.assertEqual('P1', found['FORENSIC_MSCORE_FLAG'][0]['severity'])


class FastGrowth(unittest.TestCase):
    HEADER = ['revenue', 'gross_profit', 'net_income', 'cfo', 'capex', 'fcf', 'total_assets', 'receivables', 'ppe', 'current_assets',
              'depreciation', 'sga', 'total_liabilities']

    def run_case(self, cfo, text, grade='B'):
        # Sales triple; every ratio stays the same, so only the growth term lifts the score.
        def rows(data):
            h = data[0]
            for row in data[1:]:
                if row[0] == 'FY2025':
                    for name in self.HEADER: row[h.index(name)] = str(float(row[h.index(name)]) * 3)
                    row[h.index('cfo')] = str(cfo); row[h.index('fcf')] = str(cfo - 6)
            return data
        p = run_golden.packet(); p['facts'][0]['value'] = 300; p['decision']['credibility'] = grade
        p['risk_responses'] = [dict(code='FORENSIC_MSCORE_GROWTH', interpretation=p['claims'][0]['text'],
                                    action_impact='由于缺少市场路径数据，等待观察，不输出精确交易概率。')]
        return delivery(p, rows, template=lambda t: t.replace('## 6. 估值', text + '\n## 6. 估值'))

    def test_exception_needs_both_scores_in_the_text(self):
        found = self.run_case(36, '')[1]['FORENSIC_MSCORE_GROWTH'][0]
        scores = found['detail'].split('scores: ')[1].split('. ')[0]
        self.assertEqual('P2', found['severity'])
        first, second = scores.split(', ')
        self.assertEqual(1, self.run_case(36, f'M-Score {first}')[0])
        self.assertEqual(0, self.run_case(36, f'M-Score {first}，扣除增长后 {second}'.replace('-', '−'))[0])

    def test_profit_without_cash_gets_no_exception(self):
        found = self.run_case(20, '')[1]
        self.assertIn('FORENSIC_MSCORE_FLAG', found); self.assertNotIn('FORENSIC_MSCORE_GROWTH', found)


class EarningsQuality(unittest.TestCase):
    def test_accruals_use_average_assets(self):
        found = forensic([['FY2024', 100, 10, '', 50, 50, 100], ['FY2025', 110, 11, '', 50, 34, 200]])
        self.assertIn('10.7%', found['FORENSIC_HIGH_ACCRUALS', 'P1'].message)  # 16/150; year-end assets would give 8%

    quarters = [['FY2024', 400, 50, 20, 40, 44, 400], ['FY2025', 440, 55, 22, 44, 48, 440]] + [
        ['2025Q1', 100, 50, 20, 10, 11, 400], ['2025Q2', 105, 51, 20, 10, 11, 410], ['2025Q3', 110, 52, 21, 11, 12, 420],
        ['2025Q4', 125, 55, 22, 13, 14, 440], ['2026Q1', 120, 90, 18, 40, 4, 460]]

    def test_latest_quarter_is_tested_in_earnings_mode(self):
        found = forensic(self.quarters, 'earnings')
        for code in ('FORENSIC_DSO_DIVERGENCE', 'FORENSIC_DEFERRED_DIVERGENCE', 'FORENSIC_ELEVATED_ACCRUALS'):
            self.assertIn((code, 'P2'), found)
        self.assertNotIn(('FORENSIC_DSO_DIVERGENCE', 'P2'), forensic(self.quarters, 'full'))

    def test_missing_year_ago_quarter_is_reported(self):
        rows = [r for r in self.quarters if r[0] != '2025Q1']
        self.assertIn(('FORENSIC_INTERIM_NOT_CHECKED', 'P2'), forensic(rows, 'earnings'))

    def test_ytd_conversion_keeps_decimal_places(self):
        rows = [{'period': '2025YTD3', 'revenue': '296.105'}, {'period': '2025YTD4', 'revenue': '391.035'}]
        rows = [{'period': '2025YTD1', 'revenue': '124.3'}, {'period': '2025YTD2', 'revenue': '219.659'}] + rows
        self.assertEqual('94.93', str(normalize_ytd(rows, ['revenue'])[0][-1]['revenue']))


class ChineseReports(unittest.TestCase):
    def test_amounts_move_the_decimal_point_only(self):
        for value, unit, shown in ((9.226, 'billion USD', '92.26 亿美元'), (372900, 'million CNY', '3,729 亿元人民币'),
                                   (-5.833, 'billion USD', '-58.33 亿美元'), (2.5, 'million HKD', '250 万港元'),
                                   (303154.123, 'million USD', '3,031.54123 亿美元'), (3, 'billion JPY', '30 亿 JPY')):
            self.assertEqual(shown, chinese_amount(value, unit))
        for unit in ('%', 'USD', 'million shares', 'USD per share'): self.assertIsNone(chinese_amount(1, unit))

    def test_listing_table_is_in_the_report_language(self):
        p = run_golden.packet('banks')
        p['listings'] = [dict(symbol=s, currency='CNY', price=70, fx_to_reporting=.14, underlying_shares_per_security=1,
                              action='wait', action_reason='理由') for s in 'AH']
        self.assertIn('| 观望 |', listing_display(p)); self.assertNotIn('Listing', listing_display(p))
        p['manifest']['language'] = 'en'
        self.assertIn('| wait |', listing_display(p))

    def test_traditional_chinese_report_passes(self):
        # Written by hand: the template words a Traditional Chinese report uses.
        words = {'个股投资研究报告': '個股投資研究報告', '数据截止': '數據截止', '行业附录': '行業附錄', '内在价值判断': '內在價值判斷',
                 '未来 1–3 个月市场交易方向': '未來 1–3 個月市場交易方向', '无法判断': '無法判斷', '我的判断': '我的判斷', '上行证伪': '上行證偽',
                 '下行证伪': '下行證偽', '市场最可能先交易': '市場最可能先交易', '业务详情': '業務詳情', '市场隐含': '市場隱含',
                 '情景': '情景', '未获取到': '未獲取到', '预测登记': '預測登記', '验证日期': '驗證日期', '数据来源与时间戳': '數據來源與時間戳',
                 '合成公司的收入保持稳定。': '合成公司的收入保持穩定。'}
        def convert(text):
            for a, b in words.items(): text = text.replace(a, b)
            return text
        p = run_golden.packet(); p['claims'][0]['text'] = words[p['claims'][0]['text']]
        code, found = delivery(p, template=convert)
        self.assertEqual((0, []), (code, [k for k, v in found.items() if v[0]['severity'] != 'P3']))
        bound = bind_report('{{decision}} {{fact:f1}} {{valuation:multiple}}', p)
        self.assertIn('投資動作：觀望', bound); self.assertIn('無法判斷', bound); self.assertIn('1 億美元', bound); self.assertIn('倍數法', bound)

    def test_folding_leaves_simplified_text_alone(self):
        for path in (ROOT / 'references').glob('*.md'):
            text = path.read_text(encoding='utf-8')
            self.assertEqual(text, simplified(text), path.name)


class IndustryWords(unittest.TestCase):
    def test_common_disclosure_names_count_as_the_required_kpi(self):
        for industry, table in (('semiconductors', '| Inventory days | ASP |\n|---|---|\n| 115 | +10% |'),
                                ('semiconductors', '| 存货周转天数 | 平均售价 |\n|---|---|\n| 115 | +10% |'),
                                ('banks', '| 净利息收益率 | 核心一级资本充足率 |\n|---|---|\n| 1.28% | 13.6% |')):
            issues = []
            checker.check_industry_requirements(table, [industry], 'r.md', issues)
            self.assertEqual([], [i.message for i in issues])


class EarningsTemplate(unittest.TestCase):
    HEADINGS = {'zh': ['结论先行与财报快照', '预期差与业绩质量', '收入、分部与核心 KPI', '利润率、费用与盈利质量', '现金流、资产负债表与资本配置',
                       '指引、电话会与管理层信号', '竞争、行业与市场反应', '模型、估值与公允价值变动桥', '投资论点更新与行动清单'],
                'en': ['Conclusion First and Results Snapshot', 'Surprise and Its Quality', 'Revenue, Segments and Core KPIs',
                       'Margins, Costs and Earnings Quality', 'Cash Flow, Balance Sheet and Capital Allocation',
                       'Guidance, the Call and Management Signals', 'Competition, Industry and Market Reaction',
                       'Model, Valuation and the Fair-Value Bridge', 'Thesis Update and Action List']}
    TITLE = {'zh': '# Synthetic（SYNTH）FY26 Q2 财报深度分析\n\n行业附录: saas\n', 'en': '# Synthetic (SYNTH) FY26 Q2 Earnings Deep Dive\n\nIndustry appendix: saas\n'}
    BODY = {'zh': ['{{decision}}\n\n我的判断：合成公司的收入保持稳定。上行证伪：增长超过10%。下行证伪：下降超过10%。市场最可能先交易收入。', '未获取到：一致预期。',
                   '收入 {{fact:f1}}\n\n| NRR | Rule of 40 |\n|---|---|\n| 110% | 30% |', '无。', '无。', '| 预测登记 | 验证日期 |\n|---|---|\n| 收入 90–110 | 2026-10-31 |', '无。',
                   '由 scripts/dcf.py 运行，含三种情景和市场隐含预期。{{valuation:dcf}} {{valuation:multiple}}', '数据来源与时间戳：[x](https://www.sec.gov/) 2026-01-15'],
            'en': ['{{decision}}\n\nMy view: Revenue is stable. Upside invalidation: growth above 10%. Downside invalidation: a fall above 10%. The market is most likely to trade revenue first.',
                   'Not obtained: consensus.', 'Revenue {{fact:f1}}\n\n| NRR | Rule of 40 |\n|---|---|\n| 110% | 30% |', 'None.', 'None.',
                   '| Forecast register | Validation date |\n|---|---|\n| Revenue 90–110 | 2026-10-31 |', 'None.',
                   'Run by scripts/dcf.py with three scenarios and market-implied expectations. {{valuation:dcf}} {{valuation:multiple}}',
                   'Sources and timestamps: [x](https://www.sec.gov/) 2026-01-15']}

    def test_first_coverage_from_results_passes_in_both_languages(self):
        for language in ('zh', 'en'):
            with self.subTest(language):
                p = run_golden.packet(); p['manifest'].update(mode='earnings', language=language)
                if language == 'en': p['claims'][0]['text'] = 'Revenue is stable.'
                text = self.TITLE[language] + ''.join(f'\n## {i}. {h}\n{b}\n' for i, (h, b) in
                                                      enumerate(zip(self.HEADINGS[language], self.BODY[language]), 1))
                code, found = delivery(p, template=lambda _: text, language=language)
                self.assertEqual((0, []), (code, [(k, v[0]['message']) for k, v in found.items() if v[0]['severity'] != 'P3']))


if __name__ == '__main__':
    unittest.main()
