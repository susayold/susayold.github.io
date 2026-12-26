import numpy as np, pandas as pd, json
v=pd.read_csv('forecasts.csv')
d=pd.read_csv('quarters.csv').set_index('period')
a=v.dropna(subset=['actual']).copy()
assert len(a)==880 and not a.duplicated(['model','target','horizon']).any()
assert np.allclose(a.actual,d.sales.loc[a.target])
assert (a.available.to_numpy()<d.released.loc[a.target].to_numpy()).all()
a['e']=a.forecast-a.actual
a['abs']=a.e.abs()
def metrics(g):
 t=g.actual.sum()
 i=g.dropna(subset=['lo','hi'])
 miss=(i.lo-i.actual).clip(lower=0)+(i.actual-i.hi).clip(lower=0)
 w=i.hi-i.lo
 return [len(g),100*g['abs'].sum()/t,100*g.e.sum()/t,g['abs'].mean(),g.e.clip(lower=0).sum()/len(g),len(i),sum(miss==0),w.mean(),(w+10*miss).mean()]
def dump(file,cols,rows):
 x=pd.DataFrame(rows,columns=cols.split());x.to_csv(file+'.csv',index=False);return x
s=dump('scores','horizon start model n wape bias mae over interval_n hits width winkler',[[h,t,m,*metrics(g[g.target>=t])] for (h,m),g in a.groupby(['horizon','model']) for t in ['2019Q4','2024Q1','2024Q4']])
z=a[a.horizon==1].pivot(index='target',columns='model',values='e')
assert np.allclose(z.Overlay,.8*z.Drivers+.2*z.Naive)
z['gain']=z.ETS.abs()-z.Overlay.abs()
z['sales']=d.sales
def advantage(x):return 100*x.gain.sum()/x.sales.sum()
z['rolling8']=[advantage(z.iloc[i-7:i+1]) if i>=7 else np.nan for i in range(len(z))]
z['drop11']=[advantage(z.tail(11).drop(t)) if t>='2024Q1' else np.nan for t in z.index]
z.to_csv('paired.csv')
b=json.load(open('plan.json'))
p=b['BASE']
r=p['residual']/p['sales']
def scenario(l=0,y=0,f=0,beta=r,cash=485,capex=1244.75):
 ds=p['passenger']*((1+l/p['load'])*(1+y)-1)
 e=p['ebit']+ds*(1-beta)-p['fuel']*f
 return [p['sales']+ds,e,e+cash,e+cash-capex,e/p['fuel']+f,(e+cash-capex)/p['fuel']+f]
for name,l,y,f in [('BASE',0,0,0),('FUEL_UP',0,0,.1),('DEMAND_DOWN',-.03,-.04,0),('COMBINED',-.03,-.04,.1)]:
 assert np.allclose(scenario(l,y,f)[:4],[b[name][k] for k in ['sales','ebit','cfo','fcf']],atol=.0001,rtol=0)
grid=dump('stress','load_shift yield_change fuel_change flex sales ebit cfo fcf fuel_be_ebit fuel_be_fcf',[[l,y,f,k,*scenario(l,y,f,k)] for l in [0,-.01,-.02,-.03] for y in [0,-.02,-.04] for f in [-.05,0,.05,.10] for k in [r,0]])
d['bridge']=d.cfo-d.ebit
d['capex']=-d.flight-d.ground
d['fcf']=d.cfo-d.capex
d['bridge_hat']=(d.bridge.shift(4)+d.bridge.shift(8))/2
d['capex_hat']=d.capex.shift().rolling(4).mean()
d['conditional_fcf']=d.ebit+d.bridge_hat-d.capex_hat
d['cash_error']=d.conditional_fcf-d.fcf
k=d.loc[z.index].copy()
k.to_csv('cash.csv')
if __name__=='__main__':
 print(s.query("start=='2019Q4' and (horizon==1 or model in ['Overlay','Drivers','ETS','Seasonal'])").round(2).to_string(index=False))
 print(s.query("horizon==1 and start!='2019Q4' and model in ['Overlay','Drivers','ETS']").iloc[:,:8].round(2))
 print(z[['ETS','Overlay','gain','sales','rolling8','drop11']].tail(11).round(2))
 print('wins',sum(z.rolling8>0),sum(z.gain>0),z.rolling8.min(),z.rolling8.max())
 for x in [k,k[k.index.str.endswith('Q4')],k.tail(11)]:
  print(len(x),x.cash_error.abs().mean(),(x.cash_error>0).sum(),sum((x.conditional_fcf>0)!=(x.fcf>0)),(x.bridge_hat-x.bridge).abs().mean(),(x.capex_hat-x.capex).abs().mean())
 print(k[k.index.str.endswith('Q4')][['ebit','bridge','bridge_hat','capex','fcf','conditional_fcf','cash_error']])
 print(r,scenario(),scenario(-.03,-.04),scenario(-.03,-.04,.1,0))
 print(grid.query('flex>0 and yield_change==0').pivot(index='load_shift',columns='fuel_change',values='fcf').round(1))
assert np.isclose(advantage(z.tail(11)),.7885711766)
assert sum(z.rolling8>0)==7 and z.rolling8.count()==21
assert np.isclose(scenario(f=4.25/p['fuel_rate']-1)[3],-144.38267)
assert np.allclose(a[a.model=='Seasonal'].forecast,d.sales.shift(4).loc[a[a.model=='Seasonal'].target])
assert len(grid)==96 and v.actual.isna().sum()==77
if __name__=='__main__':
 print('Reference price',scenario(f=4.25/p['fuel_rate']-1))
 print('Drop Q2 pair',advantage(z.tail(11).drop(['2024Q2','2025Q2'])))
 print('PASS')
