"""Small, auditable reconciliations of the published exhibits. Run with Python 3.11+."""
import json
from pathlib import Path
from math import isclose

root = Path(__file__).parent
rows = json.loads((root/'inputs.json').read_text())
assert len(rows)==11
for name,case in rows.items():
    x=case['inputs']
    if name=='nexus':
        result=10000*(x['early']-x['noncurrent'])
    elif name=='aegis-credit':
        result=100*x['bad']/x['total']
    elif name=='calibration':
        result=(x['brier_base']-x['brier_history'])*10000
    elif name=='limit-review':
        assert x['low']<x['delta']<x['high']<0
        result=-x['high']
    elif name=='credit-research':
        result=x['observed']/x['expected']
    elif name=='hmc':
        result=100*(x['target']/x['forecast']-1)
    elif name=='creditscope':
        # A unit fixture exercises the mapping without releasing local company data.
        assert x['assets_unit']==x['liabilities_unit'] and x['current_liabilities']>0
        result=x['current_assets']/x['current_liabilities']
    elif name=='strategy-lab':
        assert all(a<b for a,b in zip(x['last'],x['trailing']))
        result=100*(1-x['last'][0]/x['trailing'][0])
    elif name=='sme-limits':
        assert x['F001']-x['cap1']==5
        result=100*(x['F002']-x['receipt'])/x['cap2']
    elif name=='vn-mortgage':
        result=x['observations']/x['loans']
    elif name=='vn-asset-quality':
        result=(x['end_pct']-x['start_pct'])*100
    else:
        raise ValueError(name)
    assert isclose(result,case['check'],abs_tol=.005),name
    page=(root/'../../studies'/f'{name}.html').read_text()
    for marker in case['markers']:
        assert marker in page,(name,marker)
    print(name,round(result,2))
