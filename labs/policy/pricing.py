"""One-period contribution frontier. Inputs are aggregates only."""
import csv
import json
from pathlib import Path
from itertools import product

ROOT = Path(__file__).parent


def records(name):
    with (ROOT / "public" / name).open(newline='') as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def run():
    routes = records("grid.csv")
    economics = records("economics.csv")
    ids = {r['id']:r for r in routes}
    assert len(ids)==len(routes)==371 and len(economics)==1113
    assert len({(r['id'],r['reviewDecline']) for r in economics}) == 1113
    base = ids[0]
    for r in routes:
        assert r['approved']+r['review']+r['decline']==1291521
        failures = [r['badRate']>.16, base['approved']-r['approved']>.15*1291521,
                    r['review']>1.5*base['review'], r['routedEL']>.9*base['routedEL']]
        assert sum(failures)==r['breaches']
        r['fail']=[k for k,b in zip(['bad','volume','review','loss'], failures) if b]
    output=[]
    for decline, funding, loss_factor in product([.2,.3,.4],[.05,.07,.09],[1,1.25,1.5]):
        options=[]
        for e in economics:
            if e['reviewDecline']!=decline:
                continue
            i=int(e['id'])
            r=ids[i]
            ead=e['exposure']
            assert ead>0
            cost=(funding+.01)*ead+e['expectedLoss']*loss_factor+e['labor']
            capital=.10*ead
            required=cost+.15*capital
            contribution=.14*ead-cost
            if funding==.05 and loss_factor==1:
                assert abs(contribution-e['contribution'])<.01
            options.append(dict(id=i, auto=int(r['auto']), upper=int(r['upper']),
                dti=int(r['DTI']), fico=int(r['FICO']), fail=r['fail'],
                contribution=round(contribution/1e6,4), net=round((.14*ead-required)/1e6,4),
                hurdle=round(100*required/ead,5), raroc=round(100*contribution/capital,5),
                ead=round(ead/1e6,4), reviews=int(r['review']), declines=int(r['decline'])))
        assert len(options)==371
        options.sort(key=lambda x:(-x['net'],x['id']))
        feasible=[x for x in options if not x['fail']]
        lookup={r['id']:r for r in options}
        output.append(dict(d=round(decline*100),f=round(funding*100),k=loss_factor,
            count=len(feasible),winner=feasible[0] if feasible else None,
            compare=[lookup[0],lookup[1],options[0]]))
    assert all(not r['count'] for r in output)
    return output


if __name__=='__main__':
    (ROOT/'pricing.json').write_text(json.dumps(run(),indent=2)+'\n')
