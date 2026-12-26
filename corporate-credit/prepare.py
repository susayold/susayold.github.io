"""Frozen FY22–25 extract: [symbol, path, label, FY22, FY23, FY24, FY25], VND millions."""
import hashlib
import json
from pathlib import Path
import sys
from collections import defaultdict

import numpy as np
import pandas as pd

A, C, B = '', 'cash-flow-statement/', 'balance-sheet/'
YEARS = list(range(2022, 2026))
FY = [f'FY {y}' for y in YEARS]
DEC = [f"Dec '{y%100}" for y in YEARS]
JAN = [f"Jan '{y%100+1}" for y in YEARS]
cols={'sales':(A,'Revenue Revenue Growth'),'gross':(A,'Gross Profit Gross Profit Growth'),'ebit':(A,'Operating Income Operating Income Growth'),'profit':(C,'Net Income'),'cfo':(C,'Operating Cash Flow'),'da':(C,'Depreciation & Amortization'),'capex_signed':(C,'Capital Expenditures'),'interest_paid':(C,'Cash Interest Paid'),'cash':(B,'Cash & Equivalents'),'investments':(B,'Short-Term Investments'),'ar':(B,'Accounts Receivable'),'inventory':(B,'Inventory'),'ap':(B,'Accounts Payable'),'assets':(B,'Total Assets'),'liabilities':(B,'Total Liabilities'),'equity':(B,"Shareholders' Equity"),'debt':(B,'Total Debt')}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def headers(source, key):
    rows = source[key]
    require(rows, f'Missing header {key}')
    result = list(rows[0])
    for row in rows[1:]:
        require(all(not value or value == result[i] for i, value in enumerate(row)),
                f'Conflicting header {key}')
    return result


def series(source, key):
    rows = source[key]
    require(len(rows) == 1, f'Missing or duplicate {key}')
    values = pd.to_numeric(pd.Series(rows[0], index=YEARS), errors='coerce') / 1000
    require(np.isfinite(values).all(), f'Invalid amount {key}')
    return values


def build(raw, universe):
    source = defaultdict(list)
    for symbol, path, label, *values in raw:
        require(len(values) == 4, 'Expected four FY columns')
        source[symbol, path, label].append(values)
    require({k[0] for k in source} == set(universe), 'Universe mismatch')
    rows, audit = [], []
    for s in sorted(universe):
        dates = headers(source, (s, A, 'Period Ending'))
        fy = headers(source, (s, A, 'Fiscal Year'))
        for path in ([C, B] if s == 'MWG' else [C]):
            require(headers(source, (s, path, 'Fiscal Year')) == fy and
                    headers(source, (s, path, 'Period Ending')) == dates, f'{s} period mismatch')
        require(all(not label or label == FY[i] for i, label in enumerate(fy)), f'{s} invalid FY')
        if '' in dates or '' in fy:
            status = 'incomplete'
        elif any(d not in (DEC[i], JAN[i]) for i, d in enumerate(dates)):
            status = 'other_period'
        else:
            status = 'dec' if dates == DEC else 'review_jan'
        audit.append([s, status, *dates])
        if status in ('other_period', 'incomplete'):
            continue
        rev = series(source, (s, A, 'Revenue Revenue Growth'))
        ni = series(source, (s, C, 'Net Income'))
        alt = series(source, (s, A, 'Net Income Net Income Growth'))
        cfo = series(source, (s, C, 'Operating Cash Flow'))
        capex = series(source, (s, C, 'Capital Expenditures'))
        fcf = series(source, (s, C, 'Free Cash Flow'))
        require((rev > 0).all() and (capex <= 0).all(), f'{s} sign')
        require(np.allclose(cfo, series(source, (s, A, 'Operating Cash Flow Operating Cash Flow Growth')),
                            atol=.01, rtol=0), f'{s} CFO')
        require(np.allclose(fcf, cfo + capex, atol=.01, rtol=0), f'{s} FCF')
        for y in YEARS:
            rows.append([s, y, rev[y]/rev[2022]*100, ni[y]/rev[y]*100, cfo[y]/rev[y]*100,
                         fcf[y]/rev[y]*100, int(round(abs(ni[y]-alt[y]), 9) > .01), alt[y]/rev[y]*100])
    panel = pd.DataFrame(rows, columns='symbol year sales_index net_margin cfo_margin fcf_margin ni_scope_flag alt_margin'.split()).round(7)
    registry = pd.DataFrame(audit, columns=['symbol','status',*FY])
    require('MWG' in set(panel.symbol), 'Missing MWG')
    mwg = pd.DataFrame({k: series(source, ('MWG', *pair)) for k, pair in cols.items()})
    require((abs(mwg.assets-mwg.liabilities-mwg.equity) <= .002000001).all(), 'MWG balance')
    return panel, registry, mwg


def compare(panel, registry):
    p = panel.sort_values(['symbol','year']).copy()
    require(p.groupby('symbol').year.apply(list).apply(lambda v: v == YEARS).all(), 'Nonconsecutive FY')
    p['target'] = (p.sales_index*p.cfo_margin).groupby(p.symbol).shift(-1)/p.sales_index
    p = p[p.year < 2025]
    strict = registry.loc[registry.status == 'dec', 'symbol']
    records = []
    for name, group in [('all', p), ('dec', p[p.symbol.isin(strict)]),
                        ('unflagged', p[p.ni_scope_flag == 0])]:
        for field in ['net_margin', 'alt_margin']:
            cash = (group.target-group.cfo_margin).abs()
            profit = (group.target-group[field]).abs()
            cluster = (cash-profit).groupby(group.symbol).agg(['sum','count']).to_numpy()
            require(len(cluster) > 0, 'Empty sensitivity sample')
            rng = np.random.default_rng(20261226)
            draws = cluster[rng.integers(len(cluster), size=(10000,len(cluster)))].sum(axis=1)
            lo, hi = np.percentile(draws[:,0]/draws[:,1], [2.5,97.5])
            records.append([name,field,len(cluster),len(group),cash.mean(),profit.mean(),
                            (cash-profit).mean(),lo,hi])
    return pd.DataFrame(records, columns='sample profit firms pairs mae_cfo mae_profit delta low high'.split())


def main(path):
    raw = path.read_bytes()
    root = Path(__file__).resolve().parent
    universe = pd.read_csv(root/'sources.csv').symbol
    require(universe.is_unique and len(universe)==37, 'Source registry')
    panel, registry, mwg = build(json.loads(raw), universe)
    checks = compare(panel, registry)
    d = root/'data'
    d.mkdir(exist_ok=True)
    panel.to_csv(d/'panel.csv', index=False)
    mwg.to_csv(d/'mwg.csv', index_label='year')
    registry[~registry.symbol.isin(panel.symbol)].iloc[:,:2].to_csv(d/'holds.csv', index=False)
    registry.to_csv(root/'periods.csv', index=False)
    checks.to_csv(root/'sensitivity.csv', index=False, float_format='%.7f')
    print('SHA256', hashlib.sha256(raw).hexdigest(), 'flags', panel.ni_scope_flag.sum())
    print(checks.to_string(index=False))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
