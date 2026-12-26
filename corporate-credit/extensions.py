"""Supplementary checks. Loss inputs are purely hypothetical, not empirical grades."""
from engine import *
def additions():
 a=first(*base,500)
 room=a['cfads']-P['coverage']*a['service']
 risk=pd.read_csv(R/'peers.csv')
 r=risk.dropna(subset=['next_cfo'])
 z=(r.error_cfo_margin-r.error_net_margin).groupby(r.symbol).mean()
 rng=np.random.default_rng(20261226)
 ci=np.percentile(rng.choice(z.to_numpy(),(10000,len(z))).mean(axis=1),[2.5,97.5])
 print('days / rollover / headroom',room*365/a['cogs'],1-(a['cfads']/P['coverage']-a['interest']-500)/b.debt,room)
 print('CFO vs profit',z.mean(),ci)
 rows=[]
 for pool in [500,650,818,900]:
  for eligible in [1,.85,.7]:
   for advance in [.45,.6]:
    lendable=pool*eligible*advance
    rows.append([pool,eligible,advance,lendable,min(500,np.floor(lendable/10)*10)])
 emit('collateral',pd.DataFrame(rows,columns='pool eligible_fraction advance net_base conditional_before_stress'.split()))
 rows=[]
 for pd_assumed in [.006,.012,.024]:
  for lgd in [.1,.5,1.]:
   floor=.087+pd_assumed*lgd
   rows.append([pd_assumed,lgd,500*pd_assumed*lgd,floor,500*(.095-floor)])
 emit('pricing',pd.DataFrame(rows,columns='assumed_pd assumed_lgd expected_loss illustrative_floor margin_after_cost'.split()))
 # Rolling 12m update kept out of the FY25 forecast and paired panel.
 u=pd.read_csv(D/'update.csv').iloc[0]
 rows=[]
 for metric,actual,prev,owner,task in [
 ('CFO / profit',u.cfo/u.net,b.cfo/b.profit,'FP&A','Explain cash conversion'),
 ('Inventory growth vs Dec',u.inventory/b.inventory-1,0,'Collateral','Verify age and liens'),
 ('CFO / revenue',u.cfo/u.sales,b.cfo/b.sales,'Credit','Request new 13-week forecast')]:
  rows.append([metric,actual,prev,owner,task])
 emit('review',pd.DataFrame(rows,columns='metric update FY25 owner action'.split()))
 print(rows)
 # Standalone availability is unknown. Stress resources against the worst base-month cash deficit.
 out=[]
 for name,df in pd.read_csv(R/'monthly.csv').groupby('scenario'):
  for pct in [0,.25,.5,1]:
   low=df.cash.min()-b.cash*(1-pct)
   out.append([name,pct,low,max(P['floor']-low,0)])
 emit('access',pd.DataFrame(out,columns='scenario cash_access low gap'.split()))
if __name__=='__main__':additions()
