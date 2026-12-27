import unittest,itertools,math
from collections import Counter
import committee3 as c
class Review(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows={(r['case'],r['line'],r['pool'],r['terms']):r for r in c.build()}
        cls.all={x:True for x,_,_ in c.PROOF}
    def run_case(self,case='Base',line=490,pool='verified',terms='standard',proof=None):
        return c.decide(self.rows,case,line,pool,terms,self.all if proof is None else proof)
    def test_coverage(self):
        self.assertEqual(Counter(r['complete'] for r in self.rows.values()),dict(DEFER=136,RESUBMIT=1,RESTRUCTURE=407,NO_REQUEST=17))
        self.assertEqual(self.run_case()['status'],'RESUBMIT')
        self.assertEqual(list(self.rows.values()),[{**r,'shared':float(r['shared']),'down':float(r['down']),'approved':0,'drawable':0} for r in c.read('committee')])
    def test_all_evidence(self):
        for mask in itertools.product([True,False],repeat=7):
            evidence=dict(zip(self.all,mask))
            for case,line,pool,terms in self.rows:
                r=self.run_case(case,int(line),pool,terms,evidence)
                self.assertEqual((r['approved'],r['drawable']),(0,0))
                if line=='0': self.assertEqual(r['status'],'NO_REQUEST')
                elif not all(mask):
                    self.assertEqual(r['status'],'DEFER')
                    if not (mask[2] and mask[3]): self.assertEqual(float(r['base']),0)
    def test_risk(self):
        self.assertIn('pool',self.run_case(line=500)['flags'])
        self.assertIn('lot',self.run_case('Slow')['flags'])
        self.assertIn('price',self.run_case(terms='partial')['flags'])
        self.assertIn('grade',self.run_case('Fast')['flags'])
        self.assertEqual(self.run_case(pool='unverified')['status'],'DEFER')
    def test_reject(self):
        for proof in [{'authority':'yes'},{'bad':True}]:
            with self.assertRaises(ValueError): self.run_case(proof=proof)
        with self.assertRaises(KeyError):self.run_case(line=501)
        with self.assertRaises(ValueError):c.num({'bad':math.nan},'bad')
    def test_record(self):
        self.assertEqual([x['proof'] for x in c.read('record')],list(self.all))
        self.assertTrue(all(r['verified']==r['approved']==r['drawable']=='0' and r['status']=='DEFER' for r in c.read('record')))
