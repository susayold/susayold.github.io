"""VietGreen, 26 Dec 2026. Python 3.11+, numpy. VND bn, year-end cash flows.
Reconstruction of delivery/VietGreen.xlsx (blob ccd98162780ba9dd8e5cd1df86c2e6865846811a).
Run python model.py. No external data required."""
import numpy as np
T=np.arange(20)
K,U=288.1125,.7160442317914316
W=np.array([4,6,8,9,11,12,13,13,9,7,5,3])/100
def pv(a,r):
    return (a/(1+r)**np.arange(1,a.shape[-1]+1)).sum(axis=-1)
def cash(p,gen=13,u=U,k=K,d=30,om=.015):
    sales=gen*u*p/1000*(.995*1.01)**T
    cost=k*om*1.02**T
    ar=sales*d/365
    ar[...,19]=0
    return sales-cost-.2*np.maximum(0,sales-cost-k/20)-np.diff(ar,prepend=0,axis=-1)
def loan(p=3460,u=U,k=K,cap=.7):
    low=cash(p,11.7,u,k)
    lim=[k*cap,pv(low[:15],.08)/1.35,pv(low[:15],.085)/1.3,pv(low,.085)/1.2]
    debt=min(lim)
    pay=np.r_[low[:15]/1.35*debt/lim[1],np.zeros(5)]
    return debt,pay,lim
def equity(cf,debt,pay,k=K,r=.14):
    reserve=pay/2
    initial=k+debt*(.08/12*(W.cumsum()-W/2).sum()+.012-1)+reserve[0]
    free=cf-pay-np.diff(reserve,append=0)
    hold=0
    payouts=[]
    for j in range(20):
        f=free[...,j]
        locked=(pay[j]>0)&(cf[...,j]<1.15*pay[j])
        payouts.append(np.minimum(f,0)+np.where(locked,0,hold+np.maximum(f,0)))
        hold=np.where(locked,hold+np.maximum(f,0),0)
    return pv(np.stack(payouts,axis=-1),r)-initial
D,S,L=loan()
def net(p=3460,u=U,k=K,cap=.7,r=.14):
    return equity(cash(p,u=u,k=k),*loan(p,u,k,cap)[:2],k,r)
def root(f,a=2000,b=9000):
    assert f(a)*f(b)<0
    for _ in range(50):
        mid=(a+b)/2
        if f(mid)*f(a)>0:a=mid
        else:b=mid
    return (a+b)/2
def schedule():
    rows=[]
    balance=D
    for i,x in enumerate(S[:15]):
        interest=balance*.08
        rows.append([i+1,balance,interest,x-interest,x,balance+interest-x,cash(3460,11.7)[i]/x,cash(3460)[i]/x])
        balance+=interest-x
    assert abs(balance)<1e-8
    return np.array(rows)
def mc(n=50000):
    # Each construction and operating scenario persists for its full lifetime.
    rng=np.random.default_rng(20261226)
    g,u,k,d,m=[rng.triangular(*v,(n,1)) for v in [(11,13,14.5),(.55,U,.9),(.85,1,1.15),(15,30,120),(.01,.015,.02)]]
    def run(p,service=S,days=d):
        cf=cash(p,g,u,K*k,days,m)
        val=equity(cf,pv(service,.08),service,K*k[:,0])
        ds=(cf[:,:15]/service[:15]).min(1)
        return val,ds
    return run,[g,u,k,d,m]
if __name__=='__main__':
    assert abs(net()+95.170603414)<1e-7 and abs(net(3800)+75.416552874)<1e-7
    print('Debt limits',L,'project',pv(cash(3460),.1)-K,'equity',net())
    print('Thresholds: asset, fixed loan, resized, cost',root(lambda p:pv(cash(p),.1)-K),root(lambda p:equity(cash(p),D,S)),root(net),root(lambda k:net(k=k),50,350))
    for u in [.6,U,.8,.9,1]:
        print("break-even cost",u,root(lambda k:net(u=u,k=k),50,350))
        p=root(lambda p:net(p,u))
        print('use, NPV, price, debt',u,net(u=u),p,loan(p,u)[0])
    for r in [.12,.14,.16]: print("hurdle / price",r,root(lambda p:net(p,r=r)))
    print("level debt capacity",cash(3460,11.7)[:15].min()/1.35*pv(np.ones(15),.08))
    for c in [0,.3,.4,.7]:
        print('cap, loan, NPV, price',c,loan(cap=c)[0],net(cap=c),root(lambda p:net(p,cap=c)))
    print('level',D*.08/(1-1.08**-15),cash(3460,11.7)[0]/(D*.08/(1-1.08**-15)))
    np.savetxt('schedule.csv',schedule(),delimiter=',',fmt='%.8f',header='year,opening,interest,principal,service,closing,DSCR90,DSCR50',comments='')
    run,x=mc()
    print("price, debt, equity NPV [p05 median p95], share NPV>=0, min DSCR<1, min DSCR<1.35, joint pass")
    for p,s in [(3460,S),(3460,S*.8),(5000,S),(5000,loan(5000)[1])]:
        v,z=run(p,s)
        print(p,pv(s,.08),np.percentile(v,[5,50,95]),(v>=0).mean(),(z<1).mean(),(z<1.35).mean(),((v>=0)&(z>=1.35)).mean())
        if p==3460 and s is S:
            print('corr', [np.corrcoef(a[:,0],v)[0,1] for a in x], 'DSCR<1 at 30d',(run(p,s,30)[1]<1).mean(),v.max())
