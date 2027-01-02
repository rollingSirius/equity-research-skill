"""Both languages of the guides must lead to the same report, and the sync check must notice when they stop doing so."""
import ast
import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'evals')]
import check_docs_sync as sync
import run_golden
from check_research_output import calibrate, kpi_group_status, load_industry_rules, main as checker_main
from report_contract import stated_action, tables


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


@unittest.skipUnless((ROOT / sync.RECORD).exists(), 'release archives leave out .github')
class SyncCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'repo'
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', '__pycache__', '*.pdf', '*.png'))

    def edit(self, name, old, new):
        path = self.root / name
        text = path.read_text(encoding='utf-8')
        self.assertTrue(old in text, f'{name} no longer contains {old!r}')
        path.write_text(text.replace(old, new, 1), encoding='utf-8')

    def found(self):
        return ' / '.join(f'{name}: {problem}' for name, problem in sync.check(self.root))

    def test_repository_is_in_step(self):
        self.assertEqual(sync.check(ROOT), [])

    def test_change_in_one_language_is_flagged_and_not_recorded(self):
        self.edit('references/cost-of-capital.md', '。', '。补充。')
        self.assertIn('the Chinese version changed but references/cost-of-capital.en.md did not', self.found())
        with self.assertRaisesRegex(ValueError, 'only one language changed'):
            sync.update(self.root)
        sync.update(self.root, ['references/cost-of-capital.md'], 'typo in Chinese only')
        self.assertEqual(self.found(), '')
        self.assertIn('typo in Chinese only', (self.root / sync.RECORD).read_text(encoding='utf-8'))

    def test_change_in_english_only_is_flagged(self):
        self.edit('industries/banks.en.md', '# Banking', '# Bank')
        self.assertIn('the English version changed but industries/banks.md did not', self.found())

    def test_changed_threshold_is_flagged_even_when_both_files_changed(self):
        self.edit('references/valuation-methods.en.md', 'P < 0.50L', 'P < 0.55L')
        self.edit('references/valuation-methods.md', '。', '。补充。')
        sync.update(self.root)
        self.assertRegex(self.found(), r'valuation-methods\.en\.md: line \d+: numbers differ')

    def test_missing_version_and_wrong_language_link_are_flagged(self):
        (self.root / 'industries/reits.en.md').unlink()
        self.edit('README.md', 'references/data-sources.en.md', 'references/data-sources.md')
        found = self.found()
        self.assertIn('no English version: add industries/reits.en.md', found)
        self.assertRegex(found, r'README\.md: line \d+: points to the other language: references/data-sources\.md')

    def test_same_number_in_each_languages_units(self):
        self.assertEqual(sync.compare('收入 62 亿元、1.3 万家', 'Revenue 6.2 billion, 13,000 stores'), [])
        self.assertTrue(sync.compare('收入 62 亿元', 'Revenue 62 billion'))


class SameRulesTests(unittest.TestCase):
    def test_skill_file_triggers_and_routes_in_both_languages(self):
        text = read('SKILL.md')
        front = text.split('---')[1]
        for phrase in ('研究具名上市公司', '估值', '财报', 'single-stock research', 'valuation', 'earnings'):
            self.assertIn(phrase, front)
        for guide in ('references/workflow.md', 'references/workflow.en.md'):
            self.assertIn(guide, text)
            self.assertTrue((ROOT / guide).exists())

    def test_every_industry_guide_asks_for_the_required_kpis(self):
        for slug, rule in load_industry_rules().items():
            for path in (rule['appendix'], rule['appendix'].replace('.md', '.en.md')):
                text = read(path)
                parsed = tables(text)
                for group in rule['required_groups']:
                    with self.subTest(path=path, group=group['label']):
                        self.assertNotEqual(kpi_group_status(parsed, group['terms']), 'absent')

    def test_valuation_labels_follow_the_same_limits_in_both_guides(self):
        english = {'显著低估': 'Significantly undervalued', '低估': 'Undervalued', '合理': 'Fairly valued',
                   '高估': 'Overvalued', '显著高估': 'Significantly overvalued'}
        low, high = 100, 200
        for name, words in (('references/valuation-methods.md', {k: k for k in english}),
                            ('references/valuation-methods.en.md', english)):
            rules = re.findall(r'^\| ([^|]*\bP\b[^|]*?) \| ([^|]+?) \|$', read(name), re.M)
            self.assertEqual(len(rules), 5, name)
            for price in (49, 50, 84, 85, 229, 231, 300, 301):
                hits = []
                for rule, label in rules:
                    test = re.sub(r'([\d.]+)L', rf'(\1*{low})', re.sub(r'([\d.]+)H', rf'(\1*{high})', rule))
                    parts = re.split(r'(<=|<|>)', test.replace('≤', '<='))
                    value = [eval(p, {'P': price}) for p in parts[::2]]  # numbers and P from our own guide
                    compare = {'<': lambda a, b: a < b - 1e-9, '<=': lambda a, b: a <= b + 1e-9, '>': lambda a, b: a > b + 1e-9}
                    if all(compare[op](value[i], value[i + 1]) for i, op in enumerate(parts[1::2])): hits.append(label)
                self.assertEqual(hits, [words[calibrate(price, low, high)]], (name, price))

    def test_action_wording_from_either_guide(self):
        for words, action in (('分批买入**', 'buy'), ('Buy in tranches**', 'buy'), ('观望（持有者持有）', 'wait'),
                              ('Wait and see; holders hold', 'wait'), ('do not buy', None), ('buy or wait', None)):
            self.assertEqual(stated_action(words), action, words)

    def test_industry_list_in_english(self):
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['x', '--list-industries', '--language', 'en']), contextlib.redirect_stdout(out):
            checker_main()
        self.assertIn('banks\tBanks\tindustries/banks.en.md', out.getvalue())
        for line in out.getvalue().splitlines(): self.assertTrue((ROOT / line.split('\t')[2]).exists(), line)


ENGLISH_REPORT = '''# Synthetic (SYNTH) Equity Research Report

Synthetic test data, not research on a real company. Data cutoff: 2026-07-21.
Industry appendix: saas

## 1. Executive Summary
{{decision}}
My view: revenue at the synthetic company stays stable.
Upside invalidation: profit growth above 10%. Downside invalidation: revenue falls by more than 10%.
The variable the market is most likely to trade first cannot be judged without price data.

| NRR | Rule of 40 |
|---|---|
| 10% | 12 |

## 2. Business Overview
Revenue: {{fact:f1}}.
## 3. Business and Competitive Analysis
This case tests structure and calculation only, not a competitive advantage.
## 4. Management, Governance, and Capital Allocation
Governance evidence is a synthetic input and endorses no real company.
## 5. Financial Analysis and Earnings Quality
The data holds five full years and eight quarters on one basis.
## 6. Valuation
Calculated by scripts/dcf.py. The market-implied multiple is 10, and the scenarios can be recomputed from the packet.
{{valuation:dcf}}
{{valuation:multiple}}
## 7. Analyst View Summary
Not obtained: real analyst coverage. No consensus is made up here.
## 8. Recent News and Catalysts
Forecast register: revenue 90 to 110, validation date 2026-10-31.
## 9. Investment Conclusion, Counter-Case, and Position Sizing
Market path data is missing, so the action is to wait, with no precise probability.
## Appendix
Sources and timestamps: [synthetic source](https://www.sec.gov/edgar/search/) 2026-01-15.
'''


class EnglishReportTests(unittest.TestCase):
    """An English report in the English template's words passes the delivery check, and fails when a part is missing."""
    def deliver(self, template):
        packet = run_golden.packet()
        packet['manifest']['language'] = 'en'
        packet['claims'][0].update(text='revenue at the synthetic company stays stable',
                                   invalidation='Revenue falls by more than 10% next year.', rationale='Tests source links.')
        packet['decision'].update(upside_invalidation='profit growth above 10%',
                                  downside_invalidation='revenue falls by more than 10%')
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(run_golden, 'report_template', lambda p: template):
            args = run_golden.write_case(Path(tmp) / 'en', packet)
            args.language = 'en'
            out = io.StringIO()
            with contextlib.redirect_stdout(out): code = run_golden.check(args)
        return code, {i['code'] for i in json.loads(out.getvalue()) if i['severity'] in ('P0', 'P1', 'P2')}, out.getvalue()

    def test_passes(self):
        code, issues, log = self.deliver(ENGLISH_REPORT)
        self.assertEqual((code, issues), (0, set()), log)

    def test_missing_parts_fail(self):
        for removed, code in (('Upside invalidation: profit growth above 10%. ', 'REPORT_WAIT_NO_UPSIDE_DISCONFIRMATION'),
                              ('Forecast register: ', 'REPORT_NO_FORECAST_REGISTER'),
                              ('| NRR | Rule of 40 |\n|---|---|\n| 10% | 12 |\n', 'REPORT_INDUSTRY_KPI_MISSING'),
                              ('My view: ', 'REPORT_NO_JUDGMENT_MARKER')):
            self.assertIn(removed, ENGLISH_REPORT)
            self.assertIn(code, self.deliver(ENGLISH_REPORT.replace(removed, ''))[1])


class ScriptMessageTests(unittest.TestCase):
    """Nothing a script prints for an English reader may contain Chinese, and both languages must show the same values."""
    def run_script(self, *args):
        done = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
        return done.returncode, done.stdout + done.stderr

    def test_every_message_has_an_english_version_with_the_same_values(self):
        for name in ('dcf', 'check_research_output', 'report_contract'):
            source = read(f'scripts/{name}.py')
            for call in ast.walk(ast.parse(source)):
                if not isinstance(call, ast.Call): continue
                called = getattr(call.func, 'id', getattr(call.func, 'attr', ''))
                where = f'{name}.py:{call.lineno}'
                if called == 'say':
                    chinese, english = call.args
                    self.assertIsNone(sync.CJK.search(ast.get_source_segment(source, english)), where)
                    values = [sorted(re.sub(r'show_label\((.*)\)(?=[:}])', r'\1', ast.unparse(v)) for v in ast.walk(part) if isinstance(v, ast.FormattedValue))
                              for part in (chinese, english)]
                    self.assertEqual(*[str(v).replace('name_zh', 'name_en') for v in values], where)
                elif called in ('print', 'die', 'add', 'ValueError', 'add_argument', 'write', 'line'):
                    inside = {id(x) for c in ast.walk(call) if isinstance(c, ast.Call)
                              and getattr(c.func, 'id', '') in ('say', 'pick') for x in ast.walk(c)}
                    for part in ast.walk(call):
                        if id(part) not in inside and isinstance(part, ast.Constant) and isinstance(part.value, str):
                            self.assertIsNone(sync.CJK.search(part.value), where)

    def test_demos_in_both_languages(self):
        for script in ('scripts/dcf.py', 'scripts/check_research_output.py'):
            results = {}
            for language in ('zh', 'en'):
                code, text = self.run_script(script, '--demo', '--language', language)
                self.assertEqual(code, 0, text)
                self.assertEqual(bool(sync.CJK.search(text)), language == 'zh', text)
                results[language] = re.findall(r'\d+(?:[.,]\d+)*%?', re.sub(r'\[/.*?\]|（.*?）|\(.*?\)', '', text))
            if script.endswith('dcf.py'): self.assertEqual(results['zh'], results['en'])
            self.assertEqual(self.run_script(script, '--demo')[1].split('===')[0].split('[')[0],
                             self.run_script(script, '--demo', '--language', 'zh')[1].split('===')[0].split('[')[0])

    def test_errors_and_help_in_english(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / 'c.json'
            config.write_text('{"cash_flow_type": "FCFF"}')
            code, text = self.run_script('scripts/dcf.py', '--config', str(config), '--language', 'en')
            self.assertEqual((code, text), (2, '[config error] top level is missing required field `shares`\n'))
            report = Path(tmp) / 'r.md'
            report.write_text('# Acme (ACME) Equity Research Report\n\nIntrinsic value view: overvalued\n')
            code, text = self.run_script('scripts/check_research_output.py', '--report', str(report))
            self.assertEqual(code, 1)
            self.assertIn('The report has no source list', text)  # language read from the English title
            self.assertIsNone(sync.CJK.search(text), text)
        for script in ('scripts/dcf.py', 'scripts/check_research_output.py'):
            self.assertIsNone(sync.CJK.search(self.run_script(script, '--help', '--language', 'en')[1]))


if __name__ == '__main__':
    unittest.main()
