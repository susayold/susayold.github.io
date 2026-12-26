"""FinSight. Run python model.py beside the original Filing-basis.csv.
Python 3.11+, numpy, pandas. The public replay uses derived ratios only.
Outputs: metrics.csv, coefficients.csv, results.txt (redirect stdout).
"""
import hashlib
import numpy as np
import pandas as pd
raw=open('Filing-basis.csv','rb').read()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='381993622c34771c687a46ad882df36a1a661386'
a=pd.read_csv('Filing-basis.csv')
assert a.ticker.nunique()==55 and len(a)==1100
p=a.assign(approved_usdm=a.approved_usdm.where(a.original_release.eq('PASS'))).pivot(index=['ticker','year_end'],columns='metric',values='approved_usdm').reset_index()
p['yr']=(pd.to_datetime(p.year_end)-pd.Timedelta(days=7)).dt.year
assert not p.duplicated(['ticker','yr']).any()
bank=['C','BAC','JPM','USB','WFC']
q=p[~p.ticker.isin(bank)].copy()
ratio=q[(q.netIncome>0)&q.operatingCashFlow.notna()].copy()
ratio['r']=ratio.operatingCashFlow/ratio.netIncome
print('case counts, firms, <1, median')
for x in [p,q,q.dropna(subset=['netIncome','operatingCashFlow']),ratio]:
 print(len(x),x.ticker.nunique())
for y,x in [('all',ratio),*ratio.groupby('yr')]:
 print(y,len(x),x.ticker.nunique(),sum(x.r<1),x.r.median())
print('negative CFO with profits, all firms',len(p[(p.netIncome>0)&(p.operatingCashFlow<0)]))
z=q.merge(q[['ticker','yr','operatingCashFlow','year_end']].assign(yr=lambda x:x.yr-1).rename(columns={'operatingCashFlow':'next','year_end':'end'}),on=['ticker','yr'])
z=z[(z.revenue>0)].dropna(subset=['netIncome','operatingCashFlow','next']).copy()
z['year']=z.yr+1
full=z.copy()
z=z[z.year<2026].copy()
print('spacing', (pd.to_datetime(z.end)-pd.to_datetime(z.year_end)).describe())
for k,v in [('C','operatingCashFlow'),('N','netIncome'),('Y','next')]:z[k]=100*z[v]/z.revenue
z['A']=z.N-z.C
print('panel',len(z),z.ticker.nunique(),z.groupby('year').size(),sum(z.N<=0))
spec={'earnings':['N'],'cash':['C'],'joint':['C','A']}
def fit(d,lag=2):
 out=[];co=[]
 for y in [2024,2025]:
  tr=d[d.year<=y-lag];te=d[d.year==y].copy()
  te['naive']=te.C
  for name,cols in spec.items():
   X=lambda t:np.column_stack([np.ones(len(t)),t[cols]])
   b=np.linalg.lstsq(X(tr),tr.Y,rcond=None)[0]
   te[name]=X(te)@b
   co.append([y,len(tr),len(te),name,*b])
  out.append(te)
 return pd.concat(out),co
o,co=fit(z)
pd.DataFrame(co,columns=['test_year','train_n','test_n','model','intercept','slope1','slope2']).to_csv('coefficients.csv',index=False)
print(co)
names=['naive',*spec]
def err(t):return t[names].sub(t.Y,axis=0)
rows=[]
for tag,t in [('main',o),*o.groupby('year'),('one_year_lag',fit(z,1)[0]),('drop_LEN_KO',fit(z[~z.ticker.isin(['LEN','KO'])])[0]),('profitable',fit(z[z.N>0])[0])]:
 e=err(t)
 print(tag,len(t),t.ticker.nunique(),e.abs().mean().round(3).tolist())
 for k in names:rows.append([tag,len(t),t.ticker.nunique(),k,e[k].abs().mean(),np.sqrt((e[k]**2).mean()),e[k].abs().median(),e[k].mean()])
pd.DataFrame(rows,columns=['sample','n','firms','method','MAE','RMSE','MedAE','bias']).to_csv('metrics.csv',index=False)
print('firms',sorted(o.ticker.unique()))
rng=np.random.default_rng(20261226)
for i,j in [('cash','earnings'),('joint','cash'),('joint','naive'),('cash','naive')]:
 e=err(o).abs()
 d=e[i]-e[j]
 block=d.groupby(o.ticker).agg(['sum','count']).to_numpy()
 b=block[rng.integers(len(block),size=(10000,len(block)))].sum(1)
 print(i,j,'delta',d.mean(),'95%',np.percentile(b[:,0]/b[:,1],[2.5,97.5]),'wins',sum(d<0))
diff=[]
for id in o.ticker.unique():
 e=err(fit(z[z.ticker!=id])[0]).abs()
 diff.append((e.joint-e.cash).mean())
print('refit leave one firm out joint-cash',min(diff),max(diff))
print('correlations',o[['C','N','Y']].corr())
assert (pd.to_datetime(z.end)-pd.to_datetime(z.year_end)).dt.days.between(364,371).all()
print('2026 dropped',q[q.yr==2026].ticker.tolist())
print('by year 2021',ratio[ratio.yr==2021].year_end.unique())
print('missing both',set(q.ticker)-set(ratio.ticker))
print('diagnostic ratios',ratio.r.quantile([.25,.75]))
print('unfit NI MAE',(o.N-o.Y).abs().mean())
print('USD WAPE',err(o).abs().mul(o.revenue,axis=0).sum()/(o.Y.abs()*o.revenue).sum())
print('med firm',err(o).abs().groupby(o.ticker).mean().median())
print('largest errors',o.assign(e=(o.C-o.Y).abs()).nlargest(6,'e')[['ticker','year','C','Y','N']])
print('bank rows',p[p.ticker.isin(bank)].dropna(subset=['netIncome','operatingCashFlow']).shape)
print('panel shifts',z[z.year_end.str[5:7]=='01'][['ticker','year_end','end']].head(10))
print('low conversion',ratio[ratio.r<1].ticker.value_counts().head())
home=['PHM','LEN','NVR','TOL']
print('housing',ratio[ratio.ticker.isin(home)].groupby('ticker').r.agg(['count','median']))
print('no housing',err(fit(z[~z.ticker.isin(home)])[0]).abs().mean())
print('negative CFO',ratio[ratio.r<0].shape)
print('group table')
for n,b in [('banks',p[p.ticker.isin(bank)]),('other',q)]:
 b=b.dropna(subset=['netIncome','operatingCashFlow'])
 print(n,len(b),b.ticker.nunique(),sum(b.operatingCashFlow<0))
print('single benchmark 5% growth',abs(1.05*o.C-o.Y).mean())
print('top3 losses',err(o).naive.abs().nlargest(3).sum()/err(o).naive.abs().sum())
print('noprofit',q[q.ticker.isin(['GIS','DHI','CMCSA'])].groupby('ticker')[['operatingCashFlow','netIncome']].count())
print('by firm',o.groupby('ticker').size().value_counts())
print('FY26',ratio[ratio.yr==2026].ticker.tolist())
print('revenue pass',z.groupby('year').ticker.count())
extra=full[full.year==2026].copy()
tr=z[z.year<=2024]
extra['naive']=extra.operatingCashFlow
for name,cols in spec.items():
 f=lambda d:np.column_stack([np.ones(len(d)),d[cols]])
 extra['C']=100*extra.operatingCashFlow/extra.revenue
 extra['N']=100*extra.netIncome/extra.revenue
 extra['A']=extra.N-extra.C
 extra[name]=(f(extra)@np.linalg.lstsq(f(tr),tr.Y,rcond=None)[0])*extra.revenue/100
print('partial 2026',len(extra),extra.ticker.tolist(),extra[names].sub(extra.next,axis=0).abs().div(extra.revenue,axis=0).mean()*100)
full['C']=100*full.operatingCashFlow/full.revenue
full['N']=100*full.netIncome/full.revenue
full['Y']=100*full.next/full.revenue
full[['ticker','year','C','N','Y']].to_csv('ratios.csv',index=False,float_format='%.10f')
