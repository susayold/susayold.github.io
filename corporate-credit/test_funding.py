import unittest
from dataclasses import replace
from funding import Plan, CASES, simulate, capacity, boundary, historical, B, BANK, UPAS, DEPOSITS
from finance import Case, assess
from entity import forecast, FIELDS


class Funding(unittest.TestCase):
    def test_cash_and_debt(self):
        for p in CASES.values():
            for size in [0,490,500]:
                a,w=simulate(p,size)
                self.assertEqual(len(w),156)
                debt=BANK+UPAS
                for i,r in enumerate(w):
                    debt+=r['renewed']-r['upas']-r['bank_due']
                    self.assertAlmostEqual(debt,r['debt'])
                    self.assertGreaterEqual(debt,-1e-7)
                    if i:
                        self.assertEqual(w[i-1]['closing'],r['opening'])
                for i,x in enumerate(a):
                    self.assertAlmostEqual(x['assets'],x['liabilities']+x['equity'])
                    self.assertAlmostEqual(x['cfads'],x['cfo']+x['interest']-x['capex'])
                    self.assertAlmostEqual(x['cash'],w[52*i+51]['closing']+B['cash']*(1-p.access))
                    self.assertAlmostEqual(x['cash']-x['opening'],x['cfads']-x['service']+x['release']+(size if i==0 else 0))

    def test_no_renewal(self):
        a,w=simulate(Plan(roll=0))
        self.assertAlmostEqual(sum(r['bank_due'] for r in w),BANK)
        self.assertAlmostEqual(w[38]['debt'],0)
        self.assertEqual(sum(r['upas'] for r in w),UPAS)
        self.assertIsNone(a[1]['dscr'])

    def test_lot(self):
        a,w=simulate(Plan())
        self.assertEqual(w[7]['lot_inventory'],500)
        self.assertEqual(w[8]['lot_ar'],540)
        self.assertEqual(w[9]['lot_receipt'],540)
        self.assertEqual(w[12]['lot_service'],511.875)
        for name,short in [('Slow',511.875),('Discount',69.075)]:
            x=simulate(CASES[name])[0][0]
            self.assertAlmostEqual(x['lot_gap'],short)
            self.assertGreater(x['dscr'],1.25)
            self.assertEqual(capacity(CASES[name])[0],0)

    def test_hti(self):
        a,w=simulate(CASES['Deposit'])
        self.assertAlmostEqual(sum(r['sti_cash'] for r in w),DEPOSITS*.35*.98)
        self.assertAlmostEqual(a[2]['sti'],B['investments']-DEPOSITS*.35*.98)
        self.assertEqual(a[0]['cfads'],simulate(CASES['Delayed'])[0][0]['cfads'])
        self.assertGreater(min(r['closing'] for r in w[:52]),2000)
        self.assertLess(simulate(CASES['Later'])[1][0]['closing'],2000)

    def test_threshold(self):
        self.assertLess(assess(Case(roll=.9111))['room'],0)
        self.assertGreater(assess(Case(roll=.9112))['room'],0)
        self.assertEqual(boundary(Plan()),98.12)
        for p in CASES.values():
            bp=boundary(p)
            if bp is not None:
                self.assertGreaterEqual(simulate(replace(p,roll=bp/100))[0][0]['room'],0)
                self.assertLess(simulate(replace(p,roll=(bp-.01)/100))[0][0]['room'],0)
            else:
                self.assertLess(simulate(replace(p,roll=1))[0][0]['room'],0)

    def test_size(self):
        for name,size in [('Base',490),('Fast',0),('Short',240),('Buffer',410),('Pool',340)]:
            cap,tests=capacity(CASES[name])
            self.assertEqual(cap,size)
            self.assertTrue(all(r['drawable']==0 for r in tests))
        self.assertEqual(len(list(historical())),45)

    def test_actual_gap(self):
        rows=[dict(dict.fromkeys(FIELDS,'0'),entity='A',week=str(w),floor='2000',
              opening_unrestricted='2100' if w==1 else '',actual_net='-200' if w==1 else '') for w in range(1,14)]
        r=forecast(rows)
        self.assertEqual((r[0]['plan_gap'],r[0]['actual_gap'],r[0]['gap']),(0,100,100))
        self.assertEqual((r[1]['opening'],r[1]['gap']),(1900,100))
        rows[3]['actual_net']='0'
        with self.assertRaises(ValueError):
            forecast(rows)

    def test_bounds(self):
        for k,v in [('roll',1.01),('access',float('nan')),('tenor',True),('unlock',0),('sale',2.5),('slow',-1)]:
            with self.assertRaises(ValueError):
                replace(Plan(),**{k:v})
