"""Conditional stresses on the first 52 weeks of funding.py, not default predictions."""
import numpy as np
import funding as f

N, SEED = 20000, 20261227
MODES = ('shared','independent','no_extra_delay','downturn')
LINES = (0,490,500)


def draws(p,mode,n=N,seed=SEED):
    if mode not in MODES or type(n)!=int or n<20:
        raise ValueError('simulation inputs')
    rng=np.random.default_rng(seed)
    z,u=rng.normal(size=n),rng.normal(size=(10,n))
    factors=.6*z+.8*u+.85*(mode=='downturn')
    if mode=='independent':
        for row in factors:
            rng.shuffle(row)
    growth,margin,dio,dso,early,roll,rate,delay,sale,discount=factors
    extra=(delay>1.28) & (mode!='no_extra_delay')
    return dict(tech=np.clip(p.tech-.025*growth,-.2,.3),food=np.clip(p.food-.03*growth,-.2,.4),
        margin=np.clip(p.margin-.002*margin,-.04,.04),dio=np.clip(p.dio+1.2*dio,-4,20),
        dso=np.clip(p.dso+.2*dso,0,15),early=np.clip(p.early+.5*early,0,15),
        roll=np.clip(p.roll-.004*roll,0,1),rate=np.clip(p.rate+.004*rate,.01,.2),
        delay=np.minimum(8,p.delay+2*extra),sale=np.clip(p.sale+np.rint(2*sale).astype(int),2,40),
        markdown=np.clip(p.markdown+.03*discount,0,1))


def debt_flows(p,x):
    # All maturities in a path share the timing shock. No refi before the cash date.
    n=len(x['roll'])
    due=np.zeros((53,n))
    receipt=np.zeros_like(due)
    for w in f.DATES:
        due[w]=f.BANK*((1-p.front)/7+p.front*(w==1))
    bank=np.full(n,f.B['debt'])
    net=np.zeros_like(due)
    interest=np.zeros(n)
    delays=[(int(d),x['delay']==d) for d in np.unique(x['delay'])]
    for w in range(1,53):
        for d,mask in delays:
            if w+d<=52:
                receipt[w+d]+=due[w]*x['roll']*mask
        if w+p.tenor<=52:
            due[w+p.tenor]+=receipt[w]
        charge=bank*x['rate']/52
        interest+=charge
        principal=due[w]+f.UPAS*(w==10)-receipt[w]
        net[w]=charge+principal
        bank-=principal
    return net,interest


def paths(p,x,line,flows=None):
    if line not in LINES:
        raise ValueError('line')
    net,interest=debt_flows(p,x) if flows is None else flows
    b=f.B
    g=(1+x['tech'],1+x['food'],1+p.other)
    rev=sum(v*m for v,m in zip(f.SALES,g))
    gp=sum(v*m for v,m in zip(f.GP,g))+rev*x['margin']
    cost=rev-gp
    expense=(b['gross']-b['ebit']-b['da'])*(.416+.6*rev/sum(f.SALES))
    capex=rev*p.capex_rate
    da=b['da']*.9+capex/10
    sales=line*1.08*(1-x['markdown'])
    ebit=gp-expense-da+sales-line
    ar=rev*(b['ar']/sum(f.SALES)+x['dso']/365)
    stock=cost*(b['inventory']/f.COST+x['dio']/365)
    ap=(cost+stock-b['inventory'])*(b['ap']/(f.COST+b['inventory']-22244.676326705)-x['early']/365)
    wc=ar-b['ar']+stock-b['inventory']-ap+b['ap']
    coupon=line*.095/4
    tax=np.maximum(0,ebit-interest-coupon)*.2
    cf=ebit+da-wc-tax-capex
    service=net.sum(0)+line+coupon
    cash=np.full_like(cf,b['cash']*p.access)
    low=cash.copy()
    release=f.DEPOSITS*p.deposits*.98+f.OTHER*p.bonds*.75
    for w in range(1,53):
        m=sum(end<w for end in f.MONTH_END)
        length=f.MONTH_END[m]-(f.MONTH_END[m-1] if m else 0)
        seasonal=(f.SEASON[m+1]-f.SEASON[m])/length
        cash+=(gp-expense-wc)/52-seasonal-net[w]-tax/4*(w%13==0)-capex/12*(w in f.MONTH_END)
        cash+=release*(w==p.unlock)+sales*(w==x['sale']+1)-(line+coupon)*(w==13)
        low=np.minimum(low,cash)
    if not np.allclose(cash,b['cash']*p.access+cf+line+release-service,atol=1e-6,rtol=0):
        raise ArithmeticError('cash')
    return cf/service,low,cash,np.maximum(0,line+coupon-sales*(x['sale']<13))


def run():
    for name,p in f.CASES.items():
        for mode in MODES:
            x=draws(p,mode)
            flows=debt_flows(p,x)
            results={n:paths(p,x,n,flows) for n in LINES}
            for line,(ds,low,end,lot) in results.items():
                breach=ds<1.2
                gap=np.maximum(0,2000-low)
                diff=(results[500][0]<1.2).astype(float)-breach
                yield dict(case=name,line=line,mode=mode,n=N,median=np.median(ds),p05=np.quantile(ds,.05),
                    below=breach.mean(),below_one=(ds<1).mean(),cash=(gap>0).mean(),
                    hidden=((gap>0)&(end>=2000)).mean(),lot=(lot>0).mean(),
                    any_hit=(breach|(gap>0)|(lot>0)).mean(),tail=np.sort(gap)[-N//20:].mean(),
                    se=breach.std(ddof=1)/np.sqrt(N),paired=diff.mean(),paired_se=diff.std(ddof=1)/np.sqrt(N),
                    delayed=(x['delay']>0).mean())


if __name__=='__main__':
    f.write('v3-stress.csv',list(run()))
