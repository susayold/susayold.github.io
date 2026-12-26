"""Harbour | Python 3.10+, NumPy. Cash in VND million. Hedge ratios as fractions."""
import numpy as np,csv
def read(n):
 with open(n+'.csv') as f:return list(csv.reader(f))[1:]
def write(n,head,rows):
 with open(n+'.csv','w',newline='') as f:
  out=csv.writer(f);out.writerow(head.split());out.writerows(rows)
M=read('markets')
dates=[x[0] for x in M[1:]]
A=np.array([x[1:] for x in M],float)
A[:,1]=A[:,0]/A[:,1]
usd,eur,fuel=A[-1]
x,y,z=(A[1:]/A[:-1]-1).T
flows=np.array(read('flows'),float)
week=flows.reshape(13,7,-1).sum(1)
U=(week[:,2]-week[:,3]-fuel*week[:,5])*usd/1e6
E=week[:,4]*eur/1e6
F=week[:,5].sum()*fuel*usd/1e6
X=U.sum()*x;Y=-E.sum()*y;Z=-F*z*(1+x)
cases={row[0]:tuple(map(float,row[1:])) for row in read('cases')}
def path(case='Current',u=.65,e=.75,limit=1900,extra=0,cut=0):
 a,b,c,lag,access,shock=cases[case]
 cap=limit*access;debt=0;cash=2900+extra;overnight=0;term=4840;rows=[]
 for i,(_,local,income,bill,eb,gal,pay,port,opt,tax,pr,cp) in enumerate(flows):
  local=flows[i-int(lag),1] if i>=lag else 0
  j=i//7
  h=(U[j]*u*(.006-a)+E[j]*e*(b-.009)) if i%7==4 else 0
  fees=(debt*(.082+shock)+(cap-debt)*.006)/365+.18
  due=(bill+gal*fuel*(1+c))*usd*(1+a)/1e6+eb*eur*(1+b)/1e6+pay+port+opt*(1-cut)+tax+pr+cp+fees
  low=cash-due+min(h,0)
  need=max(0,1200-low-(cap-debt))
  pre=cash-due+local+income*usd*(1+a)/1e6+h+overnight*.039/365
  new=min(cap,max(0,debt+1200-pre))
  cash=pre+new-debt;debt=new;term-=pr
  overnight=0 if debt>0 else min(1500,max(0,cash-max(1200,flows[i+1,6]+flows[i+1,9] if i<90 else 0)))
  rows.append([i+1,low,need,cash,debt,fees,max(0,1200-cash),term+debt])
 return np.array(rows)
def metrics(v):
 return [-np.quantile(v,.05,axis=-1),-np.sort(v,axis=-1)[...,:3].mean(-1),v.std(axis=-1),-v.min(axis=-1)]
grid=np.array([(i/100,j/100) for i in range(81) for j in range(81)])
fx=(1-grid[:,0,None])*X+(1-grid[:,1,None])*Y
net=fx+Z
risk=np.column_stack(metrics(net)+metrics(fx))
opt=[risk[:,k].argmin() for k in [0,1,2,4,6]]
def score(u,e):
 d=(1-u)*X+(1-e)*Y
 return metrics(d+Z)+metrics(d)
if __name__=='__main__':
 print('exposure',U.sum(),E.sum(),F,usd,eur,fuel)
 print('corr',np.corrcoef([X,Y,Z]))
 print('baseline',score(0,0),score(.65,.75))
 print('optimal',grid[opt],risk[opt])
 for s in cases:
  d=path(s)
  print(s,d[:,1].min(),d[:,2].max(),d[:,3].min(),d[:,4].max(),d[:,5].sum(),sum(d[:,6]>1e-7),d[-1,3],d[:,7].max())
def best(obj,mask):
 return np.where(mask,obj,np.inf).argmin()
def funding(case,by_line=False,cut=0,u=.65,e=.75):
 lo,hi=0,20000
 for _ in range(40):
  m=(lo+hi)/2
  d=path(case,u,e,1900+m if by_line else 1900,0 if by_line else m,cut)
  if d[:,[2,6]].max()>1e-7:lo=m
  else:hi=m
 return hi
if __name__=='__main__':
 usdnet=U*1e6/usd
 ceiling=min(1-.35*week[:,5]*fuel/usdnet)
 cap=score(.65,.75)[4]
 safe=grid[:,0]<=ceiling
 print('max USD hedge avoiding short after fuel shock',ceiling,'overhedged weeks',sum(usdnet*.35<.35*week[:,5]*fuel))
 print('overhedged USD by week',np.maximum(.35*week[:,5]*fuel-.35*usdnet,0))
 choices=[(0,0),(.65,.75),(.8,.8),(.46,.17)]
 for lim in [cap,30,35,40,50,60]:
  i=best(risk[:,0],safe&(risk[:,4]<=lim))
  if safe[i] and risk[i,4]<=lim:
   print('bound',lim,grid[i],risk[i,[0,4]])
   choices.append(tuple(grid[i]))
 print('best safe FX',grid[best(risk[:,4],safe)],risk[best(risk[:,4],safe),4])
 for u,e in choices[:7]:
  d=path('FX squeeze',u,e)
  print('policy',u,e,'fuel pass-through 50%',metrics((1-u)*X+(1-e)*Y+.5*Z)[0],'FX squeeze',d[:,4].max(),d[-1,3], 'carry',U.sum()*u*.006-E.sum()*e*.009)
 for name in cases:
  d=path(name)
  print('funding',name,round(funding(name),2),round(funding(name,True),2),round(funding(name,cut=1),2), 'low, peak, gap days',1+d[:,1].argmin(),1+d[:,4].argmax(),1+d[:,2].argmax())
 d=path()
 print('low days',sum(d[:,1]<0),sum(d[:,1]<1200),'day87',d[85:87],'peak',d[d[:,4].argmax()])
 print('worst',[(dates[i],X[i],Y[i],Z[i]) for i in np.argsort(X+Y+Z)[:4]])
 print('combined no cut in access')
 cases['Full access']=(*cases['Combined'][:4],1,.04)
 print(funding('Full access'),funding('Full access',True),funding('Full access',cut=1))
 # Fixed portfolio replay, not a live trading backtest.
 policies=[(0,0),(.65,.75),(.8,.8),(.46,.17),(.55,.8),(.55,.67),(.55,.53)]
 print('split sample fixed ratios, first/last 29 shocks')
 for u,e in policies:
  v=(1-u)*X+(1-e)*Y+Z
  print(u,e,*[round(metrics(a)[0],2) for a in np.split(v,2)],round(path('Combined',u,e)[:,6].max(),2),round(path('Current',u,e)[:,4].max(),2))
 for part in [slice(0,29),slice(29,None)]:
  print('min full CFaR in half',grid[metrics(net[:,part])[0].argmin()])
 diff=[]
 for i in range(len(X)):
  diff.append(metrics(np.delete(.35*X+.25*Y+Z,i))[0]-metrics(np.delete(X+Y+Z,i))[0])
 print('leave one quarter',min(diff),max(diff))
 print('Q1 component',Z.std(),metrics(Z)[0])
 print('overhedge total',sum(.35*week[:,5]*fuel-.35*usdnet))
 print('min room per week after 35pct fuel at 55%',min(.45*usdnet-.35*week[:,5]*fuel))
 print('peaks at extra cap')
 for n in ['Slow AR','Fuel spike','Combined','Full access']:
  k=funding(n,True)
  print(n,k+1900,path(n,limit=1900+k)[:,7].max()/3200)
 write('policies','usd eur cfar total_worst3 sd worst fx_cfar fx_worst3 fx_sd fx_worst no_short_35',[[u,e,*score(u,e),u<=ceiling] for u,e in policies])
 write('history','date usd_move eur_move diesel_move usd_effect eur_effect fuel_fx open current trial',zip(dates,x,y,z,X,Y,Z,X+Y+Z,.35*X+.25*Y+Z,.45*X+.2*Y+Z))
 write('daily','case day low gap_after_line close borrowing fees gap_close gross_debt',([n,*r] for n in cases for r in path(n)))
 write('funding','case min_close peak_draw close_gap breach_days intraday_gap prefund extra_nominal prefund_cut_all',[[n,path(n)[:,3].min(),path(n)[:,4].max(),path(n)[:,6].max(),sum(path(n)[:,6]>1e-7),path(n)[:,2].max(),funding(n),funding(n,True),funding(n,cut=1)] for n in cases])
 write('frontier','FX_limit USD EUR total_CFaR FX_CFaR',([lim,*grid[j],risk[j,0],risk[j,4]] for lim in range(30,91) for j in [best(risk[:,0],safe&(risk[:,4]<=lim))]))
 floor=ceiling-.05
 feasible=(grid[:,0]<=floor)&(risk[:,4]<=35)
 assert feasible.any()
 idx=best(risk[:,0],feasible)
 print('buffered',grid[idx],risk[idx])
 u,e=grid[idx]
 print('room USD',min((1-u)*usdnet-.35*week[:,5]*fuel),'carry',U.sum()*u*.006-E.sum()*e*.009)
 print('fx cap',path('FX squeeze',u,e)[:,4].max())
 out=[]
 for u,e in [(.65,.75),(.55,.8),tuple(grid[idx])]:
  for n in ['Current','Combined','Full access']:
   k=1900+funding(n,True,u=u,e=e)
   d=path(n,u,e,k)
   interest=d[:-1,4].sum()*(.082+cases[n][-1])/365
   coverage=3200/(4*(interest+flows[:,11].sum()))
   out.append([u,e,n,k,k*cases[n][4],d[:,7].max()/3200,coverage,d[:,5].sum(),d[-1,4],path(n,u,e)[:,6].max()])
 write('capacity','usd eur case nominal usable max_debt_ebitda coverage fees end_line gap_original',out)
 write('policies','usd eur cfar total_worst3 sd worst fx_cfar fx_worst3 fx_sd fx_worst no_short_35',[[u,e,*score(u,e),u<=ceiling] for u,e in policies+[tuple(grid[idx])]])
