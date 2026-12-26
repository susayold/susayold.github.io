import csv
from itertools import product
import unittest
import committee as m
import finance as f
import risk as r


class Committee(unittest.TestCase):
    def test_all_states(self):
        count = 0
        for s,a,p in product(m.SCENARIOS,m.LINES,m.POOLS):
            row=m.metrics(s,a,p)
            for bits in product([True,False],repeat=5):
                proof=dict(zip(m.CHECKS,bits))
                result=m.decision(row,proof)
                self.assertEqual((result['approved'],result['drawable']),(0,0))
                if not all(bits):
                    self.assertEqual(result['status'],'DEFER')
                if not (proof['lien'] and proof['stock']):
                    self.assertEqual(result['base'],0)
                    self.assertAlmostEqual(result['floor'],.099)
                if result['status']=='RESUBMIT':
                    count+=1
                    self.assertTrue(all(bits))
                    self.assertGreaterEqual(result['dscr'],1.2)
                    self.assertGreaterEqual(result['low'],2000)
                    self.assertGreaterEqual(result['base'],a)
                    self.assertLessEqual(result['floor'],.095)
        self.assertEqual(count,7)

    def test_invalid(self):
        for row in [('bad',490,'verified'),('Base',400,'verified'),('Base',490,None)]:
            with self.assertRaises(ValueError):
                m.metrics(*row)
        for proof in [{},dict.fromkeys(m.CHECKS,'yes')]:
            with self.assertRaises(ValueError):
                m.decision(m.metrics('Base',490,'verified'),proof)

    def test_report_anchors(self):
        with (f.ROOT/'committee-record.csv').open() as stream:
            record=next(csv.DictReader(stream))
        self.assertEqual(record['reasons'],'BASE|PRICE|DOC')
        self.assertEqual(record['status'],'DEFER')
        self.assertAlmostEqual(float(record['dscr']),1.5941611)
        self.assertAlmostEqual(float(record['raroc']),.11)
        self.assertEqual(round(f.assess(f.CASES['Receivables'],470)['room'],2),4.15)
        self.assertAlmostEqual(r.price(490,pool='verified')['el'],.588)
        self.assertLess(f.assess(f.CASES['Rollover'],490)['coverage'],1)

    def test_exports(self):
        with (f.ROOT/'committee-scenarios.csv').open() as stream:
            rows=list(csv.DictReader(stream))
        self.assertEqual(len(rows),108)
        for row in rows:
            inputs=m.metrics(row['scenario'],int(row['line']),row['pool'])
            out=m.decision(inputs,dict.fromkeys(m.CHECKS,True))
            for key,val in out.items():
                if isinstance(val,str):
                    self.assertEqual(val,row[key])
                else:
                    self.assertAlmostEqual(val,float(row[key]),6)


if __name__=='__main__':
    unittest.main()
