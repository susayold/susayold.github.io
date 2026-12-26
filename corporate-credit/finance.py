"""Standalone MWG case in VND bn. Python 3.11+, standard library only."""
from dataclasses import dataclass, asdict
from math import isfinite
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
# Single-case model anchors, not a panel or a bank's contractual loan schedule.
CASH, DEBT, EQUITY = 4999.926, 29930.943, 33176.117
SALES, COST, EBIT, DA = 155928.146, 124926.269, 7074.899, 1890.882
WC, AR, AP = 14406.311, 253.359, 13113.9
OTHER_ASSETS, OTHER_DUES = 51425.483, 7724.659
FLOOR, COVER, COUPON, TAX = 2000, 1.20, .095, .20
SEASON = (0,300,450,200,0,300,500,800,1300,2400,1600,700,0)
MONTH_END = (4,8,13,17,21,26,30,34,39,43,47,52)


@dataclass(frozen=True)
class Case:
    growth: float = .08
    margin: float = 0
    dio: float = 0
    early: float = 0
    roll: float = .95
    rate: float = .05
    dso: float = 0
    access: float = 1
    delay: float = 0  # fraction of week 5 receipts deferred one week
    late: bool = False  # rollover unavailable at week 52 close

    def __post_init__(self):
        bounds = [(-.2,.3),(-.04,.04),(-2,15),(0,10),(0,1),(0,.2),
                  (0,10),(0,1),(0,1)]
        if type(self.late) is not bool or any(not lo <= v <= hi
                for v,(lo,hi) in zip(asdict(self).values(), bounds)):
            raise ValueError('Outside case bounds')


CASES = dict(Base=Case(), Supplier=Case(early=3.35), Retail=Case(.02,-.008,5,2),
             Rollover=Case(roll=.8), Combined=Case(-.03,-.012,8,4,.8,.07),
             Restricted=Case(access=.25), Collections=Case(delay=.8),
             Late=Case(late=True), Receivables=Case(dso=3.1))


def check(x, y, label):
    if not isfinite(x-y) or abs(x-y) > 1e-6:
        raise ArithmeticError(label)


def statements(c, line=500):
    """Consolidated pro forma with assumed on-time refinancing. Timing overlays are separate."""
    if not 0 <= line <= 50000:
        raise ValueError('line')
    cash, debt, equity, other = CASH, DEBT, EQUITY, OTHER_ASSETS
    wc, ar = WC, AR
    rows = []
    for i in range(3):
        growth = (1+c.growth)*1.05**i
        sales, cost = SALES*growth, COST*growth
        ebit = EBIT*growth + sales*c.margin
        new_ar = AR*growth + sales*c.dso/365
        ap = AP*growth - cost*c.early/365
        inventory = (WC-AR+AP)*growth + cost*c.dio/365
        new_wc = new_ar + inventory - ap
        dwc = new_wc-wc
        draw = line if i == 0 else 0
        refinance = debt*c.roll
        interest = debt*c.rate + draw*COUPON
        principal = debt-refinance+draw
        tax = max(0,ebit-interest)*TAX
        capex = sales*.009
        profit = ebit-interest-tax
        cfo, cfi, cff = profit+DA-dwc-draw, -capex, draw-principal
        cfads, service = ebit+DA-tax-capex-dwc, interest+principal
        receipts = sales-(new_ar-ar)
        suppliers = cost+dwc-(new_ar-ar)
        expenses = sales-cost-ebit-DA
        check(receipts-suppliers-expenses-tax-capex,cfads,'direct CFADS')
        check(cfo+cfi+cff,cfads-service,'cash bridge')
        opening, maturity = cash, debt
        cash += cfo+cfi+cff
        debt += cff
        equity += profit
        other += capex-DA
        assets = cash+new_ar+inventory+line+other
        liabilities = debt+ap+OTHER_DUES
        gap = assets-liabilities-equity
        check(gap,.001,'opening rounding difference')
        rows.append(dict(year=2026+i,sales=sales,cost=cost,ebit=ebit,da=DA,
            interest=interest,tax=tax,profit=profit,capex=capex,ar=new_ar,inventory=inventory,
            ap=ap,dedicated_stock=line,dwc=dwc,cfo=cfo,cfi=cfi,cff=cff,opening=opening,
            cash=cash,other_assets=other,assets=assets,liabilities=liabilities,equity=equity,
            gap=gap,maturity=maturity,refinance=refinance,draw=draw,principal=principal,
            debt=debt,cfads=cfads,service=service,dscr=cfads/service if service else None,
            receipts=receipts,suppliers=suppliers,expenses=expenses))
        wc, ar = new_wc, new_ar
    return rows


def weekly(c, x):
    """52 management buckets, 4-4-5. No implicit overdraft or automatic cash sweep."""
    balance = CASH*c.access
    rows = []
    for week in range(1,53):
        month = sum(end < week for end in MONTH_END)
        count = MONTH_END[month] - (MONTH_END[month-1] if month else 0)
        season = (SEASON[month+1]-SEASON[month])/count
        collections = x['receipts']/52*(1+c.delay*((week==6)-(week==5)))
        payments = x['suppliers']/52+season
        opex = x['expenses']/52
        tax = x['tax']/4 if week%13==0 else 0
        capex = x['capex']/12 if week in MONTH_END else 0
        interest = x['interest']/12 if week in MONTH_END else 0
        purchase = x['draw'] if week==1 else 0
        due = x['maturity']+x['draw'] if week==52 else 0
        refi = x['refinance'] if week==52 and not c.late else 0
        start = balance
        balance += collections-payments-opex-tax-capex-interest+purchase-purchase-due+refi
        rows.append(dict(week=week,opening=start,collections=collections,suppliers=payments,
                         opex=opex,tax=tax,capex=capex,interest=interest,draw=purchase,
                         purchase=purchase,gross_due=due,refinance=refi,closing=balance,
                         shortfall=max(0,FLOOR-balance)))
    check(balance,x['cash']-CASH*(1-c.access)-x['refinance']*c.late,'weekly closing')
    return rows


def assess(c, line=500):
    x = statements(c,line)[0]
    path = weekly(c,x)
    trough = min([dict(week=0,closing=CASH*c.access)]+path,key=lambda w:w['closing'])
    service = x['service']+x['refinance']*c.late
    return dict(line=line,cfads=x['cfads'],net_service=service,
                coverage=x['cfads']/service if service else None,
                room=x['cfads']-COVER*service,low=trough['closing'],week=trough['week'],
                gap=max(0,FLOOR-trough['closing']))


def limits(c):
    # Annual CFADS can increase by at most TAX*COUPON for each additional unit.
    # Weekly cash need not be monotonic because of quarterly cash taxes.
    def room(line):
        x = statements(c,line)[0]
        return x['cfads']-COVER*(x['service']+c.late*x['refinance'])
    lo, hi = 0., 50000.
    if room(hi) >= 0:
        raise ArithmeticError('capacity not bracketed')
    if room(0) >= 0:
        for _ in range(50):
            mid = (lo+hi)/2
            if room(mid)>=0:
                lo = mid
            else:
                hi = mid
    feasible = [a for a in range(10,501,10) if a<=818*.60 and
                room(a)>=0 and assess(c,a)['gap']==0]
    return dict(cash_cap=lo,collateral=818*.60,conditional=max(feasible,default=0),
                drawable=0,existing_pass=room(0)>=0 and assess(c,0)['gap']==0)


def write(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:round(v,7) if isinstance(v,float) else v for k,v in row.items()})


def export():
    annual, weeks, summary = [], [], []
    for name,c in CASES.items():
        paths = statements(c)
        if name in ('Base','Supplier','Retail','Rollover','Combined','Receivables'):
            annual.extend(dict(scenario=name,**r) for r in paths)
        weeks.extend(dict(scenario=name,**r) for r in weekly(c,paths[0]))
        summary.append(dict(scenario=name,**assess(c),**limits(c)))
    write('projections.csv',annual)
    write('weekly.csv',weeks)
    write('capacity.csv',summary)
    grid = []
    for dso in (0,1,3):
        for early in (0,3.35,5):
            for dio in range(-2,11):
                for roll in range(75,101):
                    c=Case(dso=dso,early=early,dio=dio,roll=roll/100)
                    x=statements(c)[0]
                    grid.append(dict(dso=dso,early=early,dio=dio,roll_pct=roll,
                                     dscr=x['dscr'],room=x['cfads']-COVER*x['service']))
    write('reverse.csv',grid)


if __name__ == '__main__':
    export()
