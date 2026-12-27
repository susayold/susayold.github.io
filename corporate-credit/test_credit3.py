import csv
from dataclasses import replace
import unittest
import numpy as np
import credit3 as c
import stress3 as s
import funding as f
import risk


class Study(unittest.TestCase):
    def test_borrower(self):
        self.assertEqual(c.borrower(f.Plan())['band'],'B')
        self.assertEqual(c.borrower(f.Plan(),'verified','verified')['band'],'A')
        self.assertEqual(c.borrower(f.Plan(),'adverse')['band'],'D')
        self.assertEqual(c.borrower(f.CASES['Fast'])['band'],'C')
        self.assertEqual(c.borrower(f.CASES['Delayed'])['band'],'D')
        self.assertEqual(c.borrower(f.Plan()),c.borrower(f.CASES['Slow']))

    def test_mc_matches_phase2(self):
        for p in f.CASES.values():
            x=s.draws(p,'shared',40)
            for line in s.LINES:
                ds,low,end,lot=s.paths(p,x,line)
                for i in [0,7,int(x['delay'].argmax())]:
                    plan=replace(p,**{k:v[i].item() for k,v in x.items()})
                    a,w=f.simulate(plan,line,1)
                    np.testing.assert_allclose([ds[i],low[i],end[i],lot[i]],
                        [a[0]['dscr'],min(w[0]['opening'],*(r['closing'] for r in w)),w[-1]['closing'],a[0]['lot_gap']],rtol=0,atol=1e-6)

    def test_shock_control(self):
        x=s.draws(f.Plan(),'shared')
        y=s.draws(f.Plan(),'independent')
        for k in x:
            np.testing.assert_array_equal(np.sort(x[k]),np.sort(y[k]))
        self.assertGreater(np.corrcoef(x['roll'],x['margin'])[0,1],.3)
        self.assertLess(abs(np.corrcoef(y['roll'],y['margin'])[0,1]),.03)
        self.assertTrue((s.draws(f.Plan(delay=2),'no_extra_delay')['delay']==2).all())

    def test_price(self):
        with (f.ROOT/'v3-prices.csv').open() as file:
            rows=list(csv.DictReader(file))
        self.assertEqual(len(rows),544)
        for r in rows:
            n=int(r['line'])
            q=c.quote(f.CASES[r['case']],n,r['pool'],r['terms'])
            self.assertAlmostEqual(float(r['floor']),q['floor'],6)
            self.assertAlmostEqual(q['el'],q['pd_term']*q['lgd']*q['ead'])
            self.assertAlmostEqual(1-(1-q['pd_term'])**4,q['pd_year'])
            self.assertAlmostEqual((c.QUOTE-q['floor'])*n*q['util'],(q['raroc']-c.HURDLE)*q['capital'])
            self.assertGreaterEqual(q['offered'],q['floor'])
            self.assertLessEqual(q['ead'],n)
            self.assertEqual(q['drawable'],0)
        for v in [-1,0,501,True,float('nan')]:
            with self.assertRaises(ValueError):
                c.quote(f.Plan(),v,'verified','standard')

    def test_thresholds(self):
        d={'dscr':1.2,'low':2000,'roll':.9812,'documents':0}
        statuses={r['metric']:r['status'] for r in c.alerts(d,500,.9812)}
        self.assertEqual(statuses['dscr'],'Review')
        self.assertEqual(statuses['low'],'Review')
        self.assertEqual(statuses['documents'],'Stop')
        self.assertEqual(statuses['lot'],'Missing')
        for bad in [dict(roll=1.2),dict(documents=2),dict(roll=-.2),dict(inventory_growth=-2)]:
            with self.assertRaises(ValueError):
                risk.monitor(bad)
            with self.assertRaises(ValueError):
                c.alerts(dict(inventory=bad.get('inventory_growth',0),**bad),500,.98)

    def test_workflow(self):
        for actor,evidence,clear in [(' Owner ','x',True),('control','',True),('control','x',False)]:
            with self.assertRaises(ValueError):
                c.transition('Pending','Closed',actor,owner='owner',evidence=evidence,clear=clear)
        self.assertEqual(c.transition('Pending','Closed','risk',owner='owner',evidence='ref',clear=True),'Closed')
        with self.assertRaises(ValueError):
            c.transition('Open','Closed','risk',owner='owner',evidence='ref',clear=True)

    def test_validation(self):
        with (f.ROOT/'v3-alert-validation.csv').open() as file:
            rows=list(csv.DictReader(file))
        for r in rows:
            self.assertEqual(sum(int(r[k]) for k in ['tp','fp','tn','fn']),int(r['n']))
        self.assertEqual([int(rows[7][k]) for k in ['tp','fp','fn','tn']],[8,22,8,64])

    def test_stress_export(self):
        with (f.ROOT/'v3-stress.csv').open() as stream:
            rows=list(csv.DictReader(stream))
        self.assertEqual(len(rows),204)
        for r in rows:
            a={k:float(v) for k,v in r.items() if k not in ('case','mode')}
            self.assertTrue(a['below_one']<=a['below']<=a['any_hit']<=1)
            self.assertTrue(0<=a['hidden']<=a['cash']<=a['any_hit'])
            self.assertTrue(a['lot']<=a['any_hit'])
            if a['line']==0:
                self.assertEqual(a['lot'],0)
            if a['line']==500:
                self.assertEqual(a['paired'],0)
        self.assertAlmostEqual(float(rows[2]['below']),.4055)

    def test_phase2_rebuild(self):
        with (f.ROOT/'v3-annual.csv').open() as stream:
            for row in csv.DictReader(stream):
                x=f.simulate(f.CASES[row['case']],int(row['line']))[0][int(row['year'])-2026]
                for k,v in x.items():
                    self.assertAlmostEqual(v,float(row[k]),places=6)
