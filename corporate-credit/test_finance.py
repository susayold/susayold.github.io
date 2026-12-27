import unittest
import csv
from dataclasses import replace
from finance import Case, CASES, ROOT, assess, weekly, statements, limits, CASH, DEBT, FLOOR
from entity import forecast, FIELDS


class Finance(unittest.TestCase):
    def test_anchors(self):
        for name,expected in zip(CASES,[1.5941611,1.2444147,.7884553,.7028782,.1674058]):
            self.assertAlmostEqual(assess(CASES[name])['coverage'],expected,6)

    def test_rollforward(self):
        for c in CASES.values():
            for line in (0,10,250,470,490,500):
                cash,debt=CASH,DEBT
                for x in statements(c,line):
                    cash+=x['cfo']+x['cfi']+x['cff']
                    debt+=x['cff']
                    self.assertAlmostEqual(cash,x['cash'])
                    self.assertAlmostEqual(debt,x['debt'])
                    self.assertAlmostEqual(x['assets']-x['liabilities']-x['equity'],.001)
                    self.assertAlmostEqual(x['cfo']+x['interest']+x['draw']-x['capex'],x['cfads'])

    def test_calendar(self):
        for c in CASES.values():
            x=statements(c)[0]
            path=weekly(c,x)
            self.assertEqual(len(path),52)
            for k in ('interest','tax','capex','suppliers','draw'):
                self.assertAlmostEqual(sum(w[k] for w in path),x[k])
            self.assertAlmostEqual(sum(w['collections'] for w in path),x['receipts'])
            for a,b in zip(path,path[1:]):
                self.assertEqual(a['closing'],b['opening'])
            self.assertAlmostEqual(path[-1]['closing'],x['cash']-CASH*(1-c.access)-c.late*x['refinance'])

    def test_timing(self):
        self.assertEqual(assess(CASES['Collections'])['week'],5)
        self.assertEqual(assess(CASES['Restricted'])['week'],0)
        self.assertAlmostEqual(assess(CASES['Late'])['gap'],23330.7864431,5)
        self.assertAlmostEqual(assess(CASES['Restricted'])['gap'],FLOOR-CASH*.25)

    def test_capacity(self):
        for name,expected in zip(CASES,[490,490,0,0,0,0,490,0,470]):
            c=CASES[name]
            out=limits(c)
            self.assertEqual(out['conditional'],expected)
            self.assertEqual(out['drawable'],0)
            cap=out['cash_cap']
            if cap:
                self.assertAlmostEqual(assess(c,cap)['room'],0,5)
            self.assertLess(assess(c,cap+.01)['room'],0)
            self.assertEqual(expected,max([0]+[a for a in range(10,491,10)
                if assess(c,a)['gap']==0 and assess(c,a)['room']>=0]))

    def test_reverse(self):
        x=statements(Case())[0]
        room=assess(Case())['room']
        for c in [Case(dso=room*365/x['sales']),Case(dio=room*365/x['cost']),
                  Case(roll=.95-room/(1.2*DEBT))]:
            self.assertAlmostEqual(assess(c)['coverage'],1.2)
        with (ROOT/'reverse.csv').open() as f:
            grid=list(csv.DictReader(f))
        self.assertEqual(len(grid),3042)
        for row in grid:
            due=DEBT*(1.05-float(row['roll_pct'])/100)+547.5
            cf=x['cfads']-(float(row['early'])+float(row['dio']))*x['cost']/365-float(row['dso'])*x['sales']/365
            self.assertAlmostEqual(cf-1.2*due,float(row['room']),6)

    def test_invalid(self):
        for k,v in [('roll',1.01),('access',-1),('delay',float('nan')),('late',1)]:
            with self.assertRaises(ValueError):
                replace(Case(),**{k:v})
        with self.assertRaises(ValueError):
            statements(Case(),-1)

    def test_obligor(self):
        rows=[dict(dict.fromkeys(FIELDS,'0'),entity='Example',week=str(w),
                   opening_unrestricted='40' if w==1 else '',floor='30',suppliers='5',
                   actual_net='-7' if w==1 else '') for w in range(1,14)]
        result=forecast(rows)
        self.assertEqual(result[0]['actual_closing'],33)
        self.assertEqual(result[2]['plan_gap'],5)
        self.assertEqual(result[2]['gap'],7)
        for key,value in [('entity','B'),('receipts',''),('week','3'),('verified_transfer','-2')]:
            with self.assertRaises(ValueError):
                forecast(rows[:1]+[{**rows[1],key:value}]+rows[2:])


if __name__=='__main__':
    unittest.main()
