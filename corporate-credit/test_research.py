import unittest
import json
from research import ROOT, np, pd, filings, history, reconcile, audit, predict, interval, MODELS, DRIVERS, ridge


class Study(unittest.TestCase):
    def test_history(self):
        f,b = filings()
        h = history(f)
        self.assertEqual(h.cash_ae.count(),8)
        self.assertAlmostEqual(h.group_ae.mean(),3.372107,5)
        self.assertEqual(f.at[2025,'nci'],38892115706)
        self.assertEqual(b.loc['debt','FY2025'],29930942961668)

    def test_reject_wrong_scope(self):
        f,b = filings()
        m = f.loc[2022:,['sales','parent_profit','cfo']].rename(columns={'parent_profit':'profit'})/1e9
        for y in (2024,2025):
            m.loc[y,b.index] = b['FY'+str(y)]/1e9
        reconcile(m,f,b)
        m.at[2025,'profit'] = f.at[2025,'group_profit']/1e9
        with self.assertRaises(ValueError):
            reconcile(m,f,b)

    def test_no_future_target(self):
        rng = np.random.default_rng(9)
        a = pd.DataFrame(rng.normal(size=(24,7)),columns=['cfo_margin','net_margin','target']+DRIVERS)
        a['year'] = np.repeat([2022,2023,2024],8)
        before = predict(a,'net_margin')
        a.loc[a.year>=2023,'target'] += 100
        after = predict(a,'net_margin')
        np.testing.assert_allclose(before.loc[8:15,MODELS],after.loc[8:15,MODELS])
        self.assertFalse(np.allclose(before.ridge6.tail(8),after.ridge6.tail(8)))
        with self.assertRaises(ValueError):
            ridge(a,a,DRIVERS)

    def test_cluster(self):
        np.testing.assert_allclose(interval(pd.Series([-1.,-1.,2.]),pd.Series(['A','A','B'])),[-1,2])

    def test_coverage(self):
        audit(pd.read_csv(ROOT/'periods.csv'))
        r = pd.read_csv(ROOT/'review-register.csv')
        self.assertEqual(len(r),136)
        self.assertEqual(r.priority.sum(),78)
        self.assertEqual(r.ni_scope_flag.sum(),88)
        self.assertFalse(r.vintage_verified.any())
        self.assertEqual(r.reported_on.count(),5)
        self.assertFalse(r.duplicated(['symbol','year']).any())

    def test_scores(self):
        d = pd.read_csv(ROOT/'forecast-review.csv')
        self.assertEqual(len(d),144)
        for _,g in d.groupby(['sample','basis','window']):
            self.assertEqual(g.pairs.nunique(),1)
            ref = g[g.model==g.ref].mae.item()
            np.testing.assert_allclose(g.mae-ref,g.delta,atol=2e-7)
        self.assertAlmostEqual(d.iloc[2].mae,7.802253,5)
        payload = json.loads((ROOT/'study-data.js').read_text().split(' = ',1)[1].strip()[:-1])
        np.testing.assert_allclose(pd.DataFrame(payload['scores']).mae.astype(float),d.mae)


if __name__=='__main__':
    unittest.main()
