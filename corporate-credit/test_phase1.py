"""Public synthetic checks. No issuer financial inputs required."""
import unittest
from pathlib import Path
import sqlite3
import pandas as pd
from prepare import A, B, C, DEC, FY, cols, build, compare

ROOT = Path(__file__).resolve().parent


def fixture():
    records = []
    for path in (A, B, C):
        records.extend([['MWG', path, 'Fiscal Year', *FY], ['MWG', path, 'Period Ending', *DEC]])
    values = dict.fromkeys(cols.values(), 1000)
    values.update({cols['assets']: 2000, cols['capex_signed']: -200,
                   (C, 'Free Cash Flow'): 800, (A, 'Net Income Net Income Growth'): 990,
                   (A, 'Operating Cash Flow Operating Cash Flow Growth'): 1000})
    return records + [['MWG', path, label, *([v]*4)] for (path,label),v in values.items()]


class Checks(unittest.TestCase):
    def setUp(self):
        self.rows = fixture()

    def change(self, key, value):
        next(r for r in self.rows if tuple(r[1:3]) == key)[3] = value

    def read(self):
        return build(self.rows, ['MWG'])

    def test_valid_and_threshold(self):
        p, r, m = self.read()
        self.assertEqual(m.assets.iloc[0], 2)
        self.assertEqual(p.ni_scope_flag.sum(), 0)
        self.assertEqual(compare(p,r).pairs.tolist(), [3]*6)
        self.change((A,'Net Income Net Income Growth'),989)
        self.assertEqual(self.read()[0].ni_scope_flag.sum(), 1)

    def test_duplicate(self):
        self.rows.append(self.rows[-1])
        with self.assertRaises(ValueError):
            self.read()

    def test_invalid_amounts(self):
        for key, value in [(cols['sales'],0), (cols['assets'],2003), (cols['profit'],'nan'),
                           (cols['capex_signed'],1), (cols['cfo'],float('inf')),
                           ((A,'Operating Cash Flow Operating Cash Flow Growth'),1012),
                           ((C,'Free Cash Flow'),789), ((C,'Period Ending'),"Jan '23"),
                           ((A,'Fiscal Year'),'TTM')]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.rows = fixture()
                self.change(key, value)
                self.read()

    def test_period_review(self):
        for path in (A,B,C):
            self.change((path,'Period Ending'),"Jan '23")
        self.assertEqual(self.read()[1].status.iloc[0],'review_jan')

    def test_gap(self):
        p, r, _ = self.read()
        p = p[p.year != 2023]
        with self.assertRaises(ValueError):
            compare(p, r)
        with sqlite3.connect(':memory:') as db:
            p.to_sql('panel', db, index=False)
            self.assertEqual(pd.read_sql((ROOT/'audit.sql').read_text(), db).forecasts.sum(), 1)

    def test_public_results(self):
        r = pd.read_csv(ROOT/'periods.csv')
        self.assertEqual(set(r.symbol),set(pd.read_csv(ROOT/'sources.csv').symbol))
        self.assertEqual(r.status.value_counts().to_dict(),dict(dec=23, review_jan=11, other_period=2, incomplete=1))
        s = pd.read_csv(ROOT/'sensitivity.csv')
        self.assertEqual(s.pairs.tolist(), [102,102,69,69,33,33])
        self.assertTrue(((s.mae_cfo-s.mae_profit-s.delta).abs()<1e-6).all())
        self.assertTrue(((s.low<0)&(s.high>0)).all())


if __name__ == '__main__':
    unittest.main()
