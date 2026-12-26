"""Run python replay.py with ratios.csv. No private repository or external services required."""
import numpy as np
import pandas as pd
d=pd.read_csv('ratios.csv')
d['A']=d.N-d.C
panel=d.copy()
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
z=d[d.year<2026]
o,co=fit(z)
pd.DataFrame(co,columns=['test_year','train_n','test_n','model','intercept','slope1','slope2']).to_csv('replay_coefficients.csv',index=False)
print(co)
names=['naive',*spec]
def err(t):return t[names].sub(t.Y,axis=0)
rows=[]
for tag,t in [('main',o),*o.groupby('year'),('one_year_lag',fit(z,1)[0]),('drop_LEN_KO',fit(z[~z.ticker.isin(['LEN','KO'])])[0]),('profitable',fit(z[z.N>0])[0])]:
 e=err(t)
 print(tag,len(t),t.ticker.nunique(),e.abs().mean().round(3).tolist())
 for k in names:rows.append([tag,len(t),t.ticker.nunique(),k,e[k].abs().mean(),np.sqrt((e[k]**2).mean()),e[k].abs().median(),e[k].mean()])
pd.DataFrame(rows,columns=['sample','n','firms','method','MAE','RMSE','MedAE','bias']).to_csv('replay_metrics.csv',index=False)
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
for label,test,train in [('2026',panel[panel.year==2026],panel[panel.year<=2024])]:
 print(label,'naive',(test.C-test.Y).abs().mean())
 for k,cols in spec.items():
  X=lambda frame:np.column_stack([np.ones(len(frame)),frame[cols]])
  y=X(test)@np.linalg.lstsq(X(train),train.Y,rcond=None)[0]
  print(k,abs(test.Y-y).mean())
