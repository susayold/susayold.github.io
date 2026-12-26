"""Corporate Credit & Cash Flow Intelligence. Figures in VND bn. Rates as fractions."""
from pathlib import Path
import pandas as pd,numpy as np,json,sqlite3
D=Path(__file__).parent/'data';R=D.parent/'results';R.mkdir(exist_ok=True)
P=json.loads((D/'policy.json').read_text())
m=pd.read_csv(D/'mwg.csv').set_index('year')
b=m.loc[2025]
def emit(n,frame):
 f=pd.DataFrame(frame)
 f.to_csv(R/(n+'.csv'),index=False,float_format='%.7f')
 return f
# 01-03: paired comparisons use current revenue as the common denominator
def peer():
 f=pd.read_csv(D/'panel.csv').sort_values(['symbol','year'])
 assert not f.duplicated(['symbol','year']).any() and f.notna().all().all()
 assert (f.groupby('symbol').year.apply(list).apply(lambda x:x==[2022,2023,2024,2025])).all()
 assert (f.sales_index>0).all()
 f['gap']=f.cfo_margin-f.net_margin
 f['flag']=np.select([f.cfo_margin<0,f.fcf_margin<0,f.gap<0],['CFO_NEG','FCF_NEG','BELOW_PROFIT'],'CLEAR')
 f['next_cfo']=f.groupby('symbol').cfo_margin.shift(-1)*f.groupby('symbol').sales_index.shift(-1)/f.sales_index
 for v in ['net_margin','cfo_margin']:
  f['error_'+v]=(f[v]-f.next_cfo).abs()
 emit('peers',f)
 h=f.query('year==2025')
 print('flags',f.ni_scope_flag.sum(),h.flag.value_counts().to_dict(),h.cfo_margin.median())
 print(f.groupby('year')[['error_net_margin','error_cfo_margin']].mean(),f[['error_net_margin','error_cfo_margin']].mean())
 s=f.query('symbol=="MWG"')
 assert np.allclose(s.cfo_margin,m.cfo/m.sales*100)
 print(h[h.symbol.isin(['FRT','MWG','DGW','PNJ'])][['symbol','cfo_margin','net_margin','fcf_margin']])
# 04-07: linked statements. Existing short debt rolls in part, new line repaid at month 12.
cost=b.sales-b.gross
ar_days=b.ar/b.sales*365;inv_days=b.inventory/cost*365;ap_days=b.ap/cost*365
margin=b.ebit/b.sales
def first(g,delta,stock,terms,roll,rate,line):
 sales=b.sales*(1+g)
 cogs=cost*(1+g)
 ar=sales*ar_days/365
 inv=cogs*(inv_days+stock)/365
 ap=cogs*(ap_days+terms)/365
 wc=(ar+inv-ap)-(b.ar+b.inventory-b.ap)
 ebit=sales*(margin+delta)
 da=b.da
 capex=sales*P['capex_sales']
 interest=b.debt*rate+line*P['coupon']
 tax=np.maximum(0,ebit-interest)*P['tax']
 cfads=ebit+da-tax-capex-wc
 principal=b.debt*(1-roll)+line
 service=interest+principal
 return dict(sales=sales,cogs=cogs,ar=ar,inventory=inv,ap=ap,dwc=wc,ebit=ebit,da=da,capex=capex,interest=interest,tax=tax,cfads=cfads,principal=principal,service=service,dscr=cfads/service)
def project(name,args,line):
 prev=b.to_dict();out=[];fixed=b.assets-b.cash-b.investments-b.inventory-b.ar
 rest=b.liabilities-b.ap-b.debt
 for t in range(3):
  if t==0:x=first(*args,line)
  else:
   # Carry stressed operating margins and days forward. No new line.
   x={k:prev[k]*1.05 for k in ['sales','cogs','ebit','ar','inventory','ap']}
   x['dwc']=sum((x[k]-prev[k])*a for k,a in [('ar',1),('inventory',1),('ap',-1)])
   x['interest']=prev['debt']*args[-1];x['principal']=prev['debt']*(1-args[4])
   x['tax']=max(0,x['ebit']-x['interest'])*P['tax']
   x['capex']=x['sales']*P['capex_sales'];x['da']=b.da
   x['cfads']=x['ebit']+x['da']-x['tax']-x['capex']-x['dwc']
   x['service']=x['interest']+x['principal'];x['dscr']=x['cfads']/x['service']
  draw=line if t==0 else 0
  x['profit']=x['ebit']-x['interest']-x['tax']
  x['cfo']=x['profit']+x['da']-x['dwc']-draw
  x['cfi']=-x['capex'];x['cff']=draw-x['principal']
  x['cash']=prev['cash']+x['cfo']+x['cfi']+x['cff']
  x['debt']=prev['debt']+x['cff']
  x['equity']=prev['equity']+x['profit']
  fixed+=x['capex']-x['da']
  x['fixed_other']=fixed;x['investments']=b.investments;x['dedicated_stock']=line
  x['assets']=x['cash']+b.investments+x['ar']+x['inventory']+line+fixed
  x['liabilities']=rest+x['debt']+x['ap']
  x['gap']=x['assets']-x['equity']-x['liabilities']
  x['funding_gap']=max(0,P['floor']-x['cash'])
  assert abs(x['gap'])<.002
  out.append(dict(scenario=name,year=2026+t,**x));prev=x
 return out
base=(P['base_growth'],0,0,0,P['roll'],P['old_rate'])
cases={'Base':base,'Supplier':(.08,0,0,-3.35,.95,.05),'Retail':(.02,-.008,5,-2,.95,.05),'Rollover':(.08,0,0,0,.80,.05),'Combined':(-.03,-.012,8,-4,.80,.07)}
def capacity(args):
 # Monotone because the tax benefit is below the additional debt service.
 def ok(x):return first(*args,x)['dscr']>=P['coverage']
 if not ok(0):return 0.
 lo=0.;hi=50000.
 for i in range(50):
  mid=(lo+hi)/2
  if ok(mid):lo=mid
  else:hi=mid
 return lo
def waterfall(args,proof):
 cap=capacity(args);bb=P['eligible_pool']*P['advance']
 amt=np.floor(min(cap,bb,P['request'])/P['rounding'])*P['rounding']
 return cap,bb,amt,amt if all(proof.get(k) is True for k in ('standalone','lien','refinancing','stock_audit')) else 0
# 08: transparent analyst flags, no probability mapping
def rating():
 rows=[]
 for year,r in m.iterrows():
  metrics=[r.debt/(r.ebit+r.da),r.ebit/r.interest_paid,r.cfo/r.profit if r.profit>0 else -1,(r.cfo+r.capex_signed)/r.sales*100]
  points=[int(np.searchsorted([3,4],metrics[0],side='left'))]+[int(2-np.searchsorted(v,k,side='right')) for v,k in zip([[2,4],[.8,1],[0,2]],metrics[1:])]
  total=sum(points)
  rows.append([year,*metrics,*points,total,'Review' if total>=4 else 'Watch' if total>=2 else 'Routine'])
 return emit('rating',pd.DataFrame(rows,columns='year leverage cover conversion fcf_margin p_debt p_cover p_conversion p_fcf points band'.split()))
# 09: common random numbers across alternatives
def stress():
 rng=np.random.default_rng(P['seed']);n=P['n']
 common,*u=rng.standard_normal((7,n))
 g=np.clip(.08+.04*common+.03*u[0],-.2,.3)
 d=np.clip(.004*common+.003*u[1],-.02,.02)
 stock=np.clip(-2*common+2*u[2],-10,15)
 terms=np.clip(common+1.5*u[3],-8,8)
 roll=np.clip(.95+.025*common+.02*u[4],.7,1)
 rates=np.clip(.05-.004*common+.005*u[5],.02,.10)
 out=[]
 for line in [0,250,490,500]:
  x=first(g,d,stock,terms,roll,rates,line)
  gap=np.maximum(0,P['floor']-b.cash-x['cfads']+x['service'])
  out.append([line,n,*np.percentile(x['dscr'],[5,50,95]),np.mean(x['dscr']<1.2),np.mean(x['dscr']<1),np.mean(gap>0),np.percentile(gap,95)])
 return emit('simulation',pd.DataFrame(out,columns='line n p05 p50 p95 below_target below_one gap_freq gap_p95'.split()))
# 10-11: timing stress, alerts and responsibility
def monthly(name,x):
 rows=[];cash=b.cash
 for month in range(1,13):
  # seasonal stock build peaks at month 9, fully unwinds by year-end
  season=[0,300,450,200,0,300,500,800,1300,2400,1600,700,0]
  cf=x['cfads']/12-season[month]+season[month-1]
  due=x['interest']/12+(x['principal'] if month==12 else 0)
  cash+=cf-due
  rows.append(dict(scenario=name,month=month,cfads=cf,service=due,cash=cash,gap=max(0,P['floor']-cash)))
 assert abs(cash-x['cash'])<.001
 return rows
def run():
 assert (m.assets-m.equity-m.liabilities).abs().max()<.002
 peer();print(rating().round(3))
 rows=[];paths=[];months=[];alerts=[]
 for name,args in cases.items():
  p=project(name,args,P['request']);paths+=p;x=p[0];ms=monthly(name,x);months+=ms
  cap,bb,amt,release=waterfall(args,P['evidence'])
  rows.append(dict(scenario=name,growth=args[0],margin_shock=args[1],dio_shock=args[2],dpo_shock=args[3],roll=args[4],rate=args[5],cfads=x['cfads'],service=x['service'],dscr=x['dscr'],cash_cap=cap,collateral=bb,conditional=amt,release=release,min_cash=min(t['cash'] for t in ms),dscr_490=first(*args,490)['dscr']))
  for label,value,threshold,owner,action in [('DSCR',x['dscr'],P['coverage'],'Credit','Re-size or stop'),('Cash',rows[-1]['min_cash'],P['floor'],'Treasury','Confirm bridge'),('Roll',args[4],.95,'RM','Get lender commitments')]:
   alerts.append([name,label,value,threshold,value<threshold,owner,action])
 emit('statements',paths);emit('monthly',months)
 print(emit('limits',rows).round(3).to_string(index=False));print(stress().round(4).to_string(index=False))
 emit('alerts',pd.DataFrame(alerts,columns='scenario indicator value floor breach owner action'.split()))
 grid=[]
 for days in range(-2,11):
  for roll in range(75,101):
   x=first(.08,0,days,0,roll/100,.05,500)
   grid.append([days,roll,x['dscr'],x['cfads']-P['coverage']*x['service']])
 emit('grid',pd.DataFrame(grid,columns='days roll_pct dscr headroom'.split()))
if __name__=='__main__':run()
