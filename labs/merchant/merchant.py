"""Synthetic merchant cohorts. Money is in VND millions. No personal inputs."""
from pathlib import Path
import json
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss, roc_curve
from sklearn.calibration import calibration_curve

rng = np.random.default_rng(2805)
fields = ['monthly sales', 'cash margin', 'sales CV', 'DSCR', 'largest buyer share', 'negative months']
industries = ['Retail', 'Food', 'Services']
cities = ['HCMC', 'Hanoi', 'Da Nang']


def simulate(n, period):
    # Simulate 12 monthly statements per merchant and a subsequent six-month outcome.
    sector = rng.integers(3, size=n)
    city = rng.integers(3, size=n)
    size = rng.lognormal(5.5, .62, n)
    buyer = rng.beta(2, 5, n)
    risk = rng.normal(size=n)
    sigma = np.clip(.20+.06*risk+.04*sector, .07, .55)
    sales = size[:,None]*rng.lognormal(0, sigma[:,None], (n,12))
    margin = .17-.045*risk+.019*sector-.01*period
    costs = sales*(1-margin[:,None]+rng.normal(0,.11,(n,12)))
    debt = size*rng.uniform(.07,.17,n)
    net = sales-costs
    avg = sales.mean(1)
    x = np.column_stack([avg,net.sum(1)/sales.sum(1),sales.std(1)/avg,
                         net.mean(1)/debt,buyer,(net<0).sum(1)])
    # Latent distress and a cohort shock affect labels. Neither is a feature.
    logit = -3+.74*risk+1.7*(buyer-.3)+.85*(1.4-x[:,3])+.18*period
    y = rng.binomial(1,1/(1+np.exp(-logit)))
    return x,y,sector,city,debt,sales,costs


def psi(reference, actual):
    edges = np.r_[-np.inf,np.quantile(reference,np.arange(.1,1,.1)),np.inf]
    def dist(x):
        bins = np.histogram(x,edges)[0]+.5
        return bins/bins.sum()
    a,b = dist(reference),dist(actual)
    return float(((b-a)*np.log(b/a)).sum())


def evaluate(y,p):
    f,t,_=roc_curve(y,p)
    auc=roc_auc_score(y,p)
    obs,pred=calibration_curve(y,p,n_bins=5,strategy='quantile')
    return dict(auc=float(auc),gini=float(2*auc-1),ks=float(max(t-f)),
                brier=float(brier_score_loss(y,p)),oe=float(y.sum()/p.sum()),
                bins=np.column_stack([pred,obs]).round(6).tolist())


def run():
    train,cal,test=[simulate(n,j) for j,n in enumerate([6000,2000,3000])]
    x,y,sector,city,debts,sales,costs=test
    fit=make_pipeline(StandardScaler(),LogisticRegression()).fit(*train[:2])
    def score(z):
        return fit.decision_function(z).reshape(-1,1)
    calibrator=LogisticRegression(C=1e4).fit(score(cal[0]),cal[1])
    def predict(z):
        return calibrator.predict_proba(score(z))[:,1]
    p=predict(x)
    ref=predict(train[0])
    raw=fit.predict_proba(x)[:,1]
    baseline=make_pipeline(StandardScaler(),LogisticRegression()).fit(train[0][:,[3]],train[1])
    metrics=dict(raw=evaluate(y,raw),calibrated=evaluate(y,p),
                 dscr=evaluate(y,baseline.predict_proba(x[:,[3]])[:,1]))
    boot=[]
    for _ in range(300):
        idx=rng.integers(len(y),size=len(y))
        boot.append(roc_auc_score(y[idx],p[idx]))
    # Peer cutoffs use only historical data. Health is a rank, separate from PD.
    bands=np.digitize(train[0][:,0],[150,350])
    cases=[]
    for s in range(3):
        for c in range(3):
            group=np.where((sector==s)&(city==c))[0]
            for q in [.25,.75,.95]:
                i=group[np.argsort(p[group])[int(len(group)*q)]]
                z=x[i]
                band=np.digitize(z[0],[150,350])
                pool=(train[2]==s)&(bands==band)
                local=pool&(train[3]==c)
                peers=train[0][local if local.sum()>=100 else pool]
                assert len(peers)>=100
                ranks=(peers<z).mean(0)
                health=100*np.mean([ranks[1],1-ranks[2],ranks[3],1-ranks[4]])
                impacts=fit[0].transform(z[None,:])[0]*fit[1].coef_[0]
                stresses=[]
                for shock in [0,5,10,15]:
                    # Costs fixed, 12 equal monthly payments at 1% monthly.
                    free=z[0]*(z[1]-shock/100)
                    capacity=max(0,free/1.25-debts[i])
                    limit=capacity*(1-1.01**-12)/.01
                    stresses.append(round(float(limit),3))
                assert all(a>=b for a,b in zip(stresses,stresses[1:]))
                cases.append(dict(id=int(i),industry=industries[s],city=cities[c],
                    peer_count=len(peers),local=bool(local.sum()>=100),health=round(float(health),1),
                    pd=float(p[i]),values=z.tolist(),quartiles=np.quantile(peers,[.25,.5,.75],axis=0).T.tolist(),
                    drivers=[fields[k] for k in np.argsort(-impacts) if impacts[k]>0][:2],
                    capacity=stresses,debt=float(debts[i]),sales=sales[i].round(5).tolist(),
                    costs=costs[i].round(5).tolist()))
    assert len({r['id'] for r in cases})==27 and np.all((p>0)&(p<1))
    return dict(metrics=metrics,defaults=int(y.sum()),psi=psi(ref,p),
                ci=np.quantile(boot,[.025,.975]).tolist(),cases=cases)


if __name__=='__main__':
    Path(__file__).with_name('merchant.json').write_text(json.dumps(run(),indent=2)+'\n')
