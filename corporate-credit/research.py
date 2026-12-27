"""V3 phase 1. Run without arguments for the public issuer study."""
from pathlib import Path
from collections import defaultdict
import hashlib
import json
import sys

import numpy as np
import pandas as pd
from prepare import build, require, series, YEARS, C

ROOT = Path(__file__).resolve().parent
DIGEST = '47786d4e03f9734be4209b072056df7ff22eeb0270b2fab82617c4f40d566230'
DRIVERS = ['Depreciation & Amortization', 'Change in Accounts Receivable',
           'Change in Inventory', 'Change in Accounts Payable']
BASE = ['cfo_margin', 'accrual']
MODELS = ['cash', 'income', 'blend', 'ridge2', 'ridge6']


def filings():
    f = pd.read_csv(ROOT/'mwg-filings.csv').set_index('year')
    require(list(f.index) == list(range(2017, 2026)), 'MWG years')
    require((f.parent_profit + f.nci == f.group_profit).all(), 'NCI')
    require((f.sales > 0).all() and f.cfo.notna().all(), 'MWG amounts')
    b = pd.read_csv(ROOT/'mwg-bridge.csv').set_index('field')
    require(b.index.is_unique and len(b) == 14, 'bridge')
    for y in [2024, 2025]:
        v = b['FY'+str(y)]
        require(v.assets == v.liabilities + v.equity, 'balance')
    return f, b


def reconcile(mwg, f, b):
    for y in YEARS:
        values = dict(sales=f.at[y,'sales'], profit=f.at[y,'parent_profit'], cfo=f.at[y,'cfo'])
        if y >= 2024:
            values.update(b['FY'+str(y)].to_dict())
        for k, amount in values.items():
            require(abs(mwg.loc[y,k]*1e9-amount) <= 500001, f'MWG {y} {k}')


def history(f):
    cash = f.cfo
    result = pd.DataFrame({'cfo_to_sales': cash/f.sales*100,
                           'cfo_less_group_bn': (cash-f.group_profit)/1e9})
    for k, forecast in [('cash',cash), ('parent',f.parent_profit), ('group',f.group_profit),
                        ('blend',(cash+f.group_profit)/2)]:
        result[k+'_ae'] = (cash.shift(-1)-forecast).abs()/f.sales*100
    return result


def audit(reg):
    groups = {}
    for row in pd.read_csv(ROOT/'groups.csv').itertuples():
        for s in row.symbols.split():
            require(s not in groups, 'duplicate peer')
            groups[s] = row.group
    require(set(reg.symbol)==set(groups), 'peer coverage')
    checks = pd.read_csv(ROOT/'period-checks.csv')
    expected = {(row.symbol,y) for _,row in reg.iterrows() if row.status=='review_jan'
                for y in YEARS if row['FY '+str(y)].startswith('Jan')}
    require(len(checks)==len(expected) and set(zip(checks.symbol,checks.year))==expected, 'Jan coverage')
    require((checks.period_end==checks.year.astype(str)+'-12-31').all()
            and checks.source.str.startswith('https://').fillna(False).all(), 'period evidence')
    return groups


def features(raw):
    p, reg, mwg = build(raw, pd.read_csv(ROOT/'sources.csv').symbol)
    groups = audit(reg)
    reconcile(mwg, *filings())
    src = defaultdict(list)
    for s,path,k,*vals in raw:
        src[s,path,k].append(vals)
    rows = []
    for s in p.symbol.unique():
        sales = series(src,(s,'','Revenue Revenue Growth'))
        ni = series(src,(s,C,'Net Income'))
        alt = series(src,(s,'','Net Income Net Income Growth'))
        gap = (ni-alt).abs().round(6)
        severity = (gap>=1) & ((gap>=.05*np.maximum(ni.abs(),alt.abs())) | (gap>=.001*sales))
        d = pd.DataFrame({k:series(src,(s,C,k))/sales*100 for k in DRIVERS})
        rows.append(d.assign(symbol=s,year=YEARS,priority=severity,
                             sign_change=(ni*alt<0),peer=groups[s]))
    p = p.merge(pd.concat(rows),on=['symbol','year'],validate='1:1').sort_values(['symbol','year'])
    p['dec'] = p.symbol.isin(reg.loc[reg.status=='dec','symbol'])
    p['target'] = (p.sales_index*p.cfo_margin).groupby(p.symbol).shift(-1)/p.sales_index
    return p


def ridge(train, test, fields, penalty=10.):
    require(train.year.max()<test.year.min(), 'overlapping origins')
    x = train[fields].to_numpy()
    mu, sd = x.mean(0), x.std(0)
    sd[sd<1e-10] = 1
    z = (x-mu)/sd
    y = train.target.to_numpy()
    beta = np.linalg.solve(z.T@z + penalty*np.eye(len(fields)),z.T@(y-y.mean()))
    return y.mean() + (test[fields].to_numpy()-mu)/sd @ beta


def predict(p, field):
    a = p.dropna(subset=['target']).copy()
    a['cash'] = a.cfo_margin
    a['income'] = a[field]
    a['blend'] = (a.cash+a.income)/2
    a['accrual'] = a.income-a.cash
    for year in [2023,2024]:
        train, test = a[a.year<year], a[a.year==year]
        for model, fields in [('ridge2',BASE),('ridge6',BASE+DRIVERS)]:
            a.loc[test.index,model] = ridge(train,test,fields)
    return a


def interval(diff, firms):
    cluster = diff.groupby(firms).agg(['sum','count']).to_numpy()
    rng = np.random.default_rng(20261226)
    runs = cluster[rng.integers(len(cluster),size=(10000,len(cluster)))].sum(axis=1)
    return np.percentile(runs[:,0]/runs[:,1],[2.5,97.5])


def metrics(p):
    for sample,g in [('all',p),('dec',p[p.dec]),('retail',p[p.peer=='retail']),
                     ('screened',p[~(p.priority|p.sign_change)])]:
        for field in ['net_margin','alt_margin']:
            a = predict(g,field)
            for window, u in [('fixed',a),('both',a[a.year>=2023]),
                              ('2024',a[a.year==2023]),('2025',a[a.year==2024])]:
                for m in MODELS[:3] if window=='fixed' else MODELS:
                    err = u[m]-u.target
                    require(np.isfinite(err).all(),'prediction')
                    ref = 'cash' if window=='fixed' else 'blend'
                    diff = err.abs()-(u[ref]-u.target).abs()
                    lo,hi = interval(diff,u.symbol)
                    yield [sample,field,window,m,len(u),u.symbol.nunique(),err.abs().mean(),
                           err.abs().median(),np.sqrt((err**2).mean()),err.mean(),ref,diff.mean(),lo,hi]


def register(p):
    dates = pd.read_csv(ROOT/'disclosures.csv')
    require(not dates.duplicated(['symbol','year']).any(), 'duplicate disclosure')
    require((pd.to_datetime(dates.reported_on)>pd.to_datetime(dates.year.astype(str)+'-12-31')).all(),
            'publication before close')
    q = p[['symbol','year','peer','ni_scope_flag','priority','sign_change']].merge(
        dates, how='left', on=['symbol','year'], validate='1:1')
    require(q.reported_on.count()==len(dates),'unmatched date')
    q['status'] = np.select([q.symbol=='MWG', q.priority|q.sign_change, q.ni_scope_flag==1],
                            ['parent_matched','review_first','review_gap'],default='scope_unknown')
    # A disclosure date alone cannot date a later vendor extract.
    q['vintage_verified'] = False
    return q


def run(path):
    data = Path(path).read_bytes()
    require(hashlib.sha256(data).hexdigest()==DIGEST, 'unreviewed snapshot')
    p = features(json.loads(data))
    require(len(p)==136 and p.target.count()==102, 'coverage')
    register(p).to_csv(ROOT/"review-register.csv", index=False)
    q = p.groupby(['peer','year']).agg(firms=('symbol','size'),flags=('ni_scope_flag','sum'),
        priority=('priority','sum'),sign_change=('sign_change','sum'),
        median_cfo_pct=('cfo_margin','median'),negative_cfo=('cfo_margin',lambda x:(x<0).sum()))
    q.to_csv(ROOT/'peer-review.csv',float_format='%.6f')
    out = pd.DataFrame(metrics(p), columns='sample basis window model pairs firms mae medae rmse bias ref delta low high'.split())
    out.to_csv(ROOT/'forecast-review.csv', index=False, float_format='%.7f')
    print(q[['flags','priority','sign_change']].sum(),q.loc['retail'])
    print(out[(out.basis=='net_margin') & (out['sample']=='all')].round(3).to_string(index=False))


if __name__=='__main__':
    audit(pd.read_csv(ROOT/'periods.csv'))
    h = history(filings()[0])
    print(h.round(3),h.mean())
    if len(sys.argv)>1:
        run(sys.argv[1])
