"""The public track record pages must show what the ledger holds, in both languages."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from forecast_ledger import read_ledger

FOLDER = ROOT/'track-record'
PAGES = {'README.md': 'Open', 'README.zh-CN.md': '待核对'}


class TrackRecordTests(unittest.TestCase):
    def setUp(self):
        self.entries = read_ledger(FOLDER/'forecasts.jsonl')  # raises when the hash chain is broken
        self.forecasts = [e['payload'] for e in self.entries if e['kind'] == 'forecast']
        self.reviewed = {e['payload']['forecast_id'] for e in self.entries if e['kind'] == 'review'}

    def test_every_forecast_was_entered_before_its_outcome(self):
        for e in self.entries:
            if e['kind'] == 'forecast':
                self.assertEqual('prospective', e['evaluation']['registration'], e['payload']['id'])

    def test_pages_match_the_ledger(self):
        for page, waiting in PAGES.items():
            rows = {}
            for line in (FOLDER/page).read_text(encoding='utf-8').splitlines():
                cells = [c.strip() for c in line.strip('|').split('|')]
                if line.startswith('|') and cells[-1].startswith('`'): rows[cells[-1].strip('`')] = cells
            self.assertEqual({f['id'] for f in self.forecasts}, set(rows), page)
            for f in self.forecasts:
                with self.subTest(page=page, forecast=f['id']):
                    cells = rows[f['id']]
                    shown = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', cells[3 if f['kind'] == 'valuation' else 2])]
                    self.assertEqual([f['low'], f['high']], shown)
                    self.assertEqual(f['review_date'], cells[4])
                    self.assertEqual(f['id'] not in self.reviewed, cells[5] == waiting)

    def test_published_hash_is_still_in_the_ledger(self):
        hashes = [e['hash'] for e in self.entries]
        for page in PAGES:
            published = re.findall(r'`([0-9a-f]{64})`', (FOLDER/page).read_text(encoding='utf-8'))
            self.assertTrue(published, page)
            for value in published: self.assertIn(value, hashes)


if __name__ == '__main__':
    unittest.main()
