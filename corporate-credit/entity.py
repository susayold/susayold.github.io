"""Private, single-obligor 13-week forecast. Never publish completed templates."""
import csv
import sys
from math import isfinite
from pathlib import Path

INFLOWS = ['receipts','committed_draw','verified_transfer']
OUTFLOWS = ['suppliers','payroll_other','tax','capex','interest','principal']
FIELDS = ['entity','week','opening_unrestricted','floor']+INFLOWS+OUTFLOWS+['actual_net']


def forecast(rows):
    if len(rows)!=13 or not rows[0]['entity'].strip():
        raise ValueError('one named obligor and 13 weeks required')
    result = []
    actual_closed = False
    cumulative = 0
    for week,row in enumerate(rows,1):
        if row['entity']!=rows[0]['entity'] or int(row['week'])!=week:
            raise ValueError('entity or sequence')
        def amount(k):
            v = float(row[k])
            if not isfinite(v) or (v<0 and k!='actual_net'):
                raise ValueError(k)
            return v
        if week==1:
            rolling=balance=amount('opening_unrestricted')
        elif row['opening_unrestricted']:
            raise ValueError('opening only in week 1')
        start = balance
        net=sum(map(amount,INFLOWS))-sum(map(amount,OUTFLOWS))
        balance+=net
        variance = actual_close = None
        if row['actual_net'] not in ('',None):
            if actual_closed:
                raise ValueError('non-contiguous actuals')
            variance = amount('actual_net')-net
            cumulative+=variance
            actual_close=balance+cumulative
        else:
            actual_closed=True
        prior = rolling
        rolling = actual_close if actual_close is not None else prior+net
        floor = amount('floor')
        result.append(dict(week=week,opening=prior,net=rolling-prior,closing=rolling,
                           plan_opening=start,plan_net=net,plan_closing=balance,
                           plan_gap=max(0,floor-min(start,balance)),
                           actual_gap=None if actual_close is None else max(0,floor-min(prior,actual_close)),
                           gap=max(0,floor-min(prior,rolling)),
                           variance=variance,actual_closing=actual_close))
    return result


if __name__=='__main__':
    if len(sys.argv)==1:
        with Path('entity-template.csv').open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n')
            writer.writeheader()
            writer.writerows(dict(week=w) for w in range(1,14))
    else:
        with open(sys.argv[1],encoding='utf-8-sig') as f:
            for row in forecast(list(csv.DictReader(f))):
                print(row)
