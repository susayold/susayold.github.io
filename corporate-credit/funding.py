"""V3.2 study. VND billion. Weekly illustrative flows. No lender commitments."""
from dataclasses import dataclass, replace, asdict
from math import isfinite
import csv
from finance import ROOT, check, write, FLOOR, COVER, MONTH_END, SEASON

def anchors():
    with (ROOT/'mwg-bridge.csv').open() as f:
        return {r['field']:int(r['FY2025'])/1e9 for r in csv.DictReader(f)}

B = anchors()
BANK, UPAS = 29107.659233905, 823.283727763
DEPOSITS, OTHER = 20957.060273973, 12917.209828727
SALES = (106692.813672939,46898.703807469,2336.628138959)
GP = (19077.691506909,11237.162033318,687.023859594)
COST = sum(SALES)-sum(GP)
check(sum(SALES),155928.145619367,'external revenue')
check(sum(GP),B['gross'],'gross profit')
check(BANK+UPAS,B['debt'],'short debt')
check(DEPOSITS+OTHER,B['investments'],'HTM')
DATES = (1,7,13,20,26,33,39)


@dataclass(frozen=True)
class Plan:
    tech: float=.06
    food: float=.13
    other: float=.04
    margin: float=0
    dso: float=0
    dio: float=0
    early: float=0
    roll: float=.985
    rate: float=.05
    tenor: int=13
    delay: int=0
    access: float=1
    deposits: float=0
    bonds: float=0
    unlock: int=13
    sale: int=9
    markdown: float=0
    slow: float=0
    front: float=0
    capex_rate: float=.012

    def __post_init__(self):
        for k,v in asdict(self).items():
            lo,hi = dict(tech=(-.2,.3),food=(-.2,.4),other=(-.2,.3),margin=(-.04,.04),
                         dso=(0,15),dio=(-4,20),early=(0,15),rate=(.01,.2),
                         tenor=(4,26),delay=(0,8),unlock=(1,39),sale=(2,40),capex_rate=(0,.05)).get(k,(0,1))
            if type(v) not in (int,float) or not lo<=v<=hi or (k in ('tenor','sale','delay','unlock') and type(v)!=int):
                raise ValueError(k)


CASES = {
    'Base':Plan(), 'Short':Plan(tenor=9), 'Fast':Plan(tenor=7), 'Slow':Plan(sale=17), 'Discount':Plan(markdown=.18),
    'Collection':Plan(dso=3.1), 'Supplier':Plan(early=3.35),
    'Aging':Plan(dio=5,slow=.30), 'Pool':Plan(slow=.30),
    'Restricted':Plan(access=.25), 'Buffer':Plan(dso=.65), 'Delayed':Plan(delay=2),
    'Deposit':Plan(delay=2,deposits=.35,unlock=1),
    'Later':Plan(delay=2,deposits=.35,unlock=13),
    'Mixed':Plan(delay=2,deposits=.35,bonds=.25,unlock=1,front=.5),
    'Tight':Plan(roll=.95,rate=.07,access=.5),
    'Down':Plan(tech=-.04,food=.03,margin=-.008,dio=5,dso=1,early=2,roll=.96,rate=.07,
                markdown=.18,sale=17,slow=.30,front=.5)
}


def ladder(p):
    # Each replacement matures after the assumed tenor after funding. UPAS runs off.
    dues, funds = [0.]*180, [0.]*180
    for w in DATES:
        dues[w] += BANK*((1-p.front)/len(DATES)+p.front*(w==1))
    bank = BANK+UPAS
    for w in range(1,157):
        due = dues[w]
        funds[w+p.delay] += due*p.roll
        if w+p.delay+p.tenor<=156:
            dues[w+p.delay+p.tenor] += due*p.roll
        upas = UPAS if w==10 else 0
        interest = bank*p.rate/52
        bank += funds[w]-due-upas
        yield dict(week=w,bank_due=due,upas=upas,renewed=funds[w],interest_old=interest,debt=bank)


def simulate(p, line=500, years=3, *, coupon_rate=.095):
    if type(coupon_rate) not in (int,float) or not 0 <= coupon_rate <= 1:
        raise ValueError('coupon_rate')
    if type(line) not in (float,int) or not 0<=line<=500 or years not in (1,2,3):
        raise ValueError('size or horizon')
    cash, ar, stock, ap, equity, sti = [B[k] for k in ('cash','ar','inventory','ap','equity','investments')]
    residual = B['assets']-cash-ar-stock-sti
    fixed_dues = B['liabilities']-ap-B['debt']
    locked = cash*(1-p.access)
    sales = SALES
    out, path = [], []
    schedule = list(ladder(p))
    for y in range(years):
        rows = schedule[y*52:y*52+52]
        draw = line if not y else 0
        sale = draw*1.08*(1-p.markdown)
        coupon = draw*coupon_rate*13/52
        gross = sum(r['bank_due']+r['upas'] for r in rows)+draw
        refi = sum(r['renewed'] for r in rows)
        interest = sum(r['interest_old'] for r in rows)+coupon
        growth = (p.tech,p.food,p.other) if not y else (.04,.07,.03)
        sales = tuple(x*(1+g) for x,g in zip(sales,growth))
        rev = sum(sales)
        gp = sum(x*g/base for x,g,base in zip(sales,GP,SALES))+rev*p.margin
        cost = rev-gp
        opex = (B['gross']-B['ebit']-B['da'])*(.4*1.04**(y+1)+.6*rev/sum(SALES))
        capex = rev*p.capex_rate
        da = B['da']*.9**(y+1)+sum(a['capex'] for a in out)/5+capex/10
        ebit = gp-opex-da+sale-draw
        ar1 = rev*(B['ar']/sum(SALES)+p.dso/365)
        stock1 = cost*(B['inventory']/COST+p.dio/365)
        purchases = cost+stock1-stock
        dpo = 365*B['ap']/(COST+B['inventory']-22244.676326705)-p.early
        ap1 = purchases*dpo/365
        wc = ar1-ar+stock1-stock-(ap1-ap)
        tax = max(0,ebit-interest)*.20
        profit = ebit-interest-tax
        cfo = profit+da-wc
        cfads = cfo+interest-capex
        service = gross-refi+interest
        check(rev-ar1+ar-(purchases-ap1+ap)-opex+sale-draw-tax-capex,cfads,'direct CFADS')
        release = (DEPOSITS*p.deposits*.98+OTHER*p.bonds*.75) if not y else 0
        # Haircuts are availability reserves, remainder stays invested.
        sti -= release
        cfi = release-capex
        cff = draw+refi-gross
        opening = cash
        lot_cash = 0
        lot_gap = 0
        for w,r in enumerate(rows,1):
            month = sum(end<w for end in MONTH_END)
            count = MONTH_END[month]-(MONTH_END[month-1] if month else 0)
            season = (SEASON[month+1]-SEASON[month])/count
            receipts = (rev-ar1+ar)/52
            suppliers = (purchases-ap1+ap)/52+season
            inflow = release if w==p.unlock else 0
            purchase = draw if w==1 else 0
            funding = draw if w==1 else 0
            sold = sale if w==p.sale else 0
            receipt = sale if w==p.sale+1 else 0
            repayment = draw+coupon if w==13 else 0
            lot_cash += receipt
            if w==13:
                lot_gap = max(0,repayment-lot_cash)
            operating = receipts-suppliers-opex/52-tax/4*(w%13==0)-capex/12*(w in MONTH_END)
            start = cash-locked
            cash += operating+inflow+receipt-purchase+funding-repayment-r['interest_old']-r['bank_due']-r['upas']+r['renewed']
            path.append(dict(**r,opening=start,receipts=receipts,suppliers=suppliers,operating=operating,
                sti_cash=inflow,draw=funding,lot_buy=purchase,lot_sale=sold,lot_receipt=receipt,
                lot_inventory=draw*(w<p.sale),lot_ar=sale*(w==p.sale),lot_service=repayment,
                closing=cash-locked,gap=max(0,FLOOR-(cash-locked))))
        check(cash-opening,cfo+cfi+cff,'weekly vs annual')
        residual += capex-da
        equity += profit
        assets = cash+ar1+stock1+sti+residual
        liabilities = rows[-1]['debt']+ap1+fixed_dues
        check(assets,liabilities+equity,'balance')
        out.append(dict(year=2026+y,tech=sales[0],food=sales[1],other=sales[2],sales=rev+sale,
            gross_profit=gp+sale-draw,cost=cost+draw,opex=opex,da=da,ebit=ebit,interest=interest,
            tax=tax,profit=profit,ar=ar1,stock=stock1,purchases=purchases,dpo=dpo,ap=ap1,wc=wc,
            cfo=cfo,capex=capex,release=release,cfi=cfi,cff=cff,opening=opening,cash=cash,sti=sti,
            debt=rows[-1]['debt'],assets=assets,liabilities=liabilities,equity=equity,cfads=cfads,
            gross_service=gross+interest,refi=refi,service=service,gross_dscr=cfads/(gross+interest) if gross+interest else None,
            dscr=cfads/service if service>1e-7 else None,room=cfads-COVER*service,
            lot_sale=sale,lot_gap=lot_gap))
        ar,stock,ap=ar1,stock1,ap1
    return out,path


def collateral(p):
    # Separate pledged pool. Do not count the merchandise financed by the new loan.
    aged = 818*p.slow
    return (818-aged)*.60


def evaluate(p,line):
    a,w = simulate(p,line,1)
    a = a[0]
    low,week = min([(w[0]['opening'],0)]+[(r['closing'],r['week']) for r in w])
    reasons = []
    if a['room'] < 0: reasons.append('DSCR')
    elif a['dscr'] is None or a['dscr'] < 1.25: reasons.append('buffer')
    if low < FLOOR+200: reasons.append('cash')
    if a['lot_gap']>0: reasons.append('lot')
    if line>collateral(p): reasons.append('pool')
    return dict(line=line,low=low,week=week,gap=max(0,FLOOR-low),eligible=collateral(p),
                reasons='+'.join(reasons) or 'review',drawable=0)


def capacity(p):
    tests = [evaluate(p,n) for n in range(0,501,10)]
    return max([r['line'] for r in tests if r['reasons']=='review'],default=0),tests


def boundary(p,line=500):
    # Minimum renewal per maturity on a 1 bp grid, annual DSCR only.
    def ok(bp):
        a = simulate(replace(p,roll=bp/10000),line,1)[0][0]
        return a['room']>=0 and a['service']>0
    lo,hi = 0,10000
    if not ok(hi):
        return None
    while lo<hi:
        mid=(lo+hi)//2
        if ok(mid): hi=mid
        else: lo=mid+1
    return lo/100


def historical():
    actual = dict(borrow=95295.856613706,repay=97452.806375076,debt=27773.993200298,
                  cash=6456.049337234,investments=53314.856677219)
    check(B['debt']+actual['borrow']-actual['repay'],actual['debt'],'9M26 debt')
    for tenor in range(6,15):
        _,w = simulate(Plan(tenor=tenor),0,1)
        model = dict(borrow=sum(r['renewed'] for r in w[:39]),
                     repay=sum(r['bank_due']+r['upas'] for r in w[:39]),
                     debt=w[38]['debt'],cash=w[38]['closing'],investments=B['investments'])
        for key,value in model.items():
            yield dict(tenor=tenor,metric=key,actual=actual[key],model=value,error=value-actual[key])


def export():
    write('v3-9m.csv',list(historical()))
    annual, weekly, sizing, grid, summary = [],[],[],[],[]
    for name,p in CASES.items():
        cap,tests = capacity(p)
        sizing.extend(dict(case=name,**r) for r in tests)
        for n in [0,490,500]:
            a,w = simulate(p,n)
            annual.extend(dict(case=name,line=n,**r) for r in a)
            weekly.extend(dict(case=name,line=n,**r) for r in w[:52])
            summary.append(dict(case=name,**tests[n//10],cap=cap,min_roll_pct=boundary(p,n),
                                dscr=a[0]['dscr'],gross_dscr=a[0]['gross_dscr'],lot_gap=a[0]['lot_gap']))
    for dso in [0,.5,1,3.1]:
        for dio in [0,1,3,5]:
            for early in [0,1,2,3.35]:
                p = Plan(dso=dso,dio=dio,early=early)
                a=simulate(p,500,1)[0][0]
                grid.append(dict(dso=dso,dio=dio,early=early,room=a['room'],dscr=a['dscr'],
                                 min_roll_pct=boundary(p),**evaluate(p,500)))
    for file,rows in [('v3-annual',annual),('v3-weeks',weekly),('v3-sizing',sizing),
                      ('v3-capacity',summary),('v3-reverse',grid),
                      ('v3-drivers',[dict(case=k,**asdict(p)) for k,p in CASES.items()])]:
        write(file+'.csv',rows)


if __name__=='__main__':
    export()
