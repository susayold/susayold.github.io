import unittest
import csv
import numpy as np
import finance as f
import risk as r


class RiskTests(unittest.TestCase):
    def test_grade_edges(self):
        self.assertEqual(r.grade(3,4,1,2)['score'],0)
        self.assertEqual(r.grade(4,2,.8,0)['score'],4)
        self.assertEqual(r.grade(4.1,1,.7,-1)['score'],8)
        self.assertEqual(r.grade(2,.9,1,3)['band'],'Review')
        self.assertEqual(r.grade(2,4,1,3,True)['band'],'Review')
        self.assertEqual(r.grade(None,4,1,3)['band'],'Incomplete')
        self.assertEqual(r.grade(float('nan'),4,1,3)['band'],'Incomplete')

    def test_migration(self):
        rows=r.ratings()
        self.assertEqual([x['score'] for x in rows[:4]],[0,4,2,2])
        x=next(row for row in rows if row['period']=='2026F Rollover')
        self.assertEqual((x['raw'],x['band']),('Routine','Review'))

    def test_paths_match_phase2(self):
        for name,c in f.CASES.items():
            if name in ('Restricted','Late'):
                continue
            for a in r.LINES:
                inputs=[np.array([x]) for x in (c.growth,c.margin,c.dio,c.early,c.roll,c.rate,c.dso,c.delay)]
                dscr,gap,end=r.paths(inputs,a)
                x=f.assess(c,a)
                self.assertAlmostEqual(dscr[0],x['coverage'])
                self.assertAlmostEqual(gap[0],x['gap'])
                self.assertAlmostEqual(end[0],max(0,f.FLOOR-f.statements(c,a)[0]['cash']))

    def test_seed_and_aggregation(self):
        rows=r.simulation()
        with (f.ROOT/'stress.csv').open() as stream:
            old=list(csv.DictReader(stream))
        self.assertEqual(len(old),16)
        for row,expect in zip(rows,old):
            for k,v in row.items():
                if k=='mode':
                    self.assertEqual(v,expect[k])
                else:
                    self.assertAlmostEqual(v,float(expect[k]),6)
            self.assertAlmostEqual(row['weekly_gap']-row['year_gap'],row['missed'])
            self.assertLessEqual(row['below_one'],row['below_target'])
            self.assertLessEqual(row['joint'],min(row['weekly_gap'],row['below_target']))
            self.assertGreaterEqual(row['paired_delta'],0)
        self.assertAlmostEqual(rows[3]['below_target'],.291)
        self.assertEqual(rows[11]['missed']*r.N,70)

    def test_independent_sampler(self):
        a=r.shocks('independent')
        b=r.shocks('extended')
        self.assertLess(abs(np.corrcoef(a[0],a[4])[0,1]),.05)
        self.assertGreater(np.corrcoef(b[0],b[4])[0,1],.5)
        self.assertFalse(np.array_equal(b[0],r.shocks('extended',seed=11)[0]))

    def test_pricing_hurdle(self):
        self.assertEqual(len(r.prices()),216)
        for row in r.prices():
            self.assertLessEqual(row['drawn'],row['ead'])
            self.assertLessEqual(row['ead'],row['line'])
            self.assertAlmostEqual(row['el'],row['pd']*(row['ead']-row['recovery']))
            self.assertAlmostEqual((row['coupon']-row['floor'])*row['drawn'],row['profit_above_hurdle'])
            self.assertAlmostEqual((row['raroc']-.15)*row['capital'],row['profit_above_hurdle'])
            self.assertEqual(row['drawable'],0)

    def test_collateral_and_price(self):
        self.assertAlmostEqual(r.price()['floor'],.099)
        self.assertEqual(r.price()['base'],0)
        self.assertAlmostEqual(r.price(pool='verified')['floor'],.0882)
        self.assertFalse(r.price(pool='verified')['base_pass'])
        self.assertTrue(r.price(490,pool='verified')['base_pass'])
        self.assertAlmostEqual(r.price(util=.6,ccf=.5)['ead'],400)
        for bad in [dict(pd=-1),dict(util=0),dict(ccf=1.1),dict(line=0),dict(pool='?'),
                    dict(coupon=float('nan')),dict(capital=0)]:
            with self.assertRaises(ValueError):
                r.price(**bad)

    def test_monitoring(self):
        data={k:t for k,op,t,*_ in r.RULES}
        self.assertTrue(all(row['status']=='Clear' for row in r.monitor(data)))
        self.assertTrue(all(row['status']=='Missing' for row in r.monitor({})))
        alerts=r.alerts()
        self.assertEqual(len(alerts),63)
        self.assertEqual([x['status'] for x in alerts[:7]],['Review']*3+['Clear']*3+['Stop'])
        self.assertEqual(sum(x['status']=='Stop' for x in alerts if x['scenario']=='Late'),3)


if __name__=='__main__':
    unittest.main()
