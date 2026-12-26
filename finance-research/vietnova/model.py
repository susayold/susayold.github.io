"""VietNova. Python 3.10+, stdlib only. Run from this directory. VND million.
Source Strategy.xlsx blob 097441d22159d64a1b2131200abf0e18a532473c.
Policy, Projects, Bridge, Outlook and aggregated simulation events.
"""
import csv,itertools,datetime as dt
from collections import defaultdict
r=.155*.65+.082*.8*.35
projects={'F':(2600,540,700,810,890,940),'W':(1800,420,530,560,590,690),'D':(1300,180,320,430,540,590)}
sets=[''.join(g) for i in range(4) for g in itertools.combinations(projects,i)]
def cost(s):return sum(projects[k][0] for k in s)
def benefit(s,y):return sum(projects[k][y] for k in s)
def npv(s,rate=r,shock=0,over=0,part=0,fee=.02):
    delayed=cost(s)*part
    return sum(benefit(s,i)*(1-shock)/(1+rate)**i for i in range(1,6))-cost(s)*(1+over)+delayed-delayed*(1+fee)/(1+rate)**(180/365)
with open('settlements.csv') as f:
    data=list(csv.DictReader(f))
def replay(s,part=0,late=0,rate=.075,receipt=1,fee=.02,release=0,start_month=1):
    # Existing interest/tax included. Charge delta interest on month-opening RCF;
    # allow a theoretical uncapped facility to measure missing funding.
    flows=defaultdict(float);ref={};opening={};prev=3790.43718091477
    for row in data:
        d=dt.date.fromisoformat(row['day'])
        opening.setdefault(d.month,prev)
        flows[d]+=float(row['net_other'])
        flows[d+dt.timedelta(days=late if (d.month,d.day)==(1,7) else 0)]+=float(row['receipts'])
        prev=float(row['reference_rcf']);ref[d]=(prev,float(row['reference_cash']))
    date=lambda m,d:dt.date(2027,m,d)
    flows[date(start_month,1)]+=release-cost(s)*(1-part)
    flows[date(6,30)]-=cost(s)*part*(1+fee)
    flows[date(12,31)]+=benefit(s,1)*receipt*(start_month==1)
    debt=3790.43718091477;cash=1200;interest=0;path=[];month=0
    for d,amt in sorted(flows.items()):
        if month!=d.month:month=d.month;start=debt
        if (d+dt.timedelta(days=1)).month!=month:
            charge=(rate*start-.075*opening[month])/12
            amt-=charge;interest+=charge
        cash+=amt
        draw=max(-debt,1200-cash)
        debt+=draw;cash+=draw
        path.append((str(d),debt,cash,12000-debt))
        if not s and not part and late==0 and rate==.075 and release==0 and d in ref:
            assert max(abs(debt-ref[d][0]),abs(cash-ref[d][1]))<1e-6
    day,peak,*_=max(path,key=lambda row:row[1])
    return dict(peak=peak,day=day,unused=12000-peak,interest_delta=interest,end_debt=debt+3600,lev=(debt+3600)/3935.69098,path=path)
def eligible(s,budget,buf,res):return cost(s)<=budget and res['unused']>=buf and res['lev']<=3
if __name__=='__main__':
    assert abs(npv('WD')-227.89336)<1e-4
    assert abs(replay('')['end_debt']-9011.7619494)<1e-6
    for s in sets[1:]:
        print(s,cost(s),*[round(v,3) for v in [npv(s),npv(s,shock=.05),npv(s,shock=.1),npv(s,rate=.15),npv(s)/(cost(s)+npv(s))*100]])
    print('phased',npv('W')+npv('D')/(1+r))
    rows=[];paths=[]
    for part,late,rate,receipt in [(0,0,.075,1),(.2,0,.075,1),(0,10,.075,1),(.2,10,.075,1),(0,0,.105,1),(0,0,.075,0)]:
        for s in sets:
            res=replay(s,part,late,rate,receipt)
            path=res.pop('path')
            rows.append(dict(project=s or 'hold',defer=part,delay=late,rate=rate,first_receipt=receipt,cost=cost(s),operating_npv=npv(s),contract_pv_at_wacc=npv(s,part=part),**res))
            if s in ('','WD','W') and rate==.075 and receipt==1:
                print(s,part,late,*(round(x,3) if type(x)==float else x for x in res.values()))
                paths.extend([[s or 'hold',part,late,*x] for x in path])
    with open('scenarios.csv','w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
    with open('paths.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow(['project','defer','delay','date','required_rcf','cash','unused']);out.writerows(paths)
    for b in [0,600,1200,1800,2400]:
        for part in [0,.2]:
            allowed=[s for s in sets if eligible(s,3600,b,replay(s,part))]
            print('buffer',b,part,max(allowed,key=lambda s:npv(s)) or 'hold')
    with open('accounts.csv') as f:accounts=[list(map(float,x)) for x in list(csv.reader(f))[1:]]
    sales=sum(x[1] for x in accounts)
    contrib=sum(x[2] for x in accounts)
    gaps=[v*t-c for _,v,c,t in accounts]
    print('sales, contribution, ratio, gap, largest 2',sales,contrib,contrib/sales,sum(gaps),sum(sorted(gaps)[-2:])/sum(gaps))
    print('bridge',4105.68119-551.76449-2831.74362+1893.5736+366.04335+56.02685+159.85575+273.90913+69.42206)
    print('uplift',564.67738/sales,'net cash per DSO day',95278.50969/365)
    for part in [0,.2]:
        x=replay('WD',part)
        print('split',part,'annual debt slack',3*3935.69098-x['end_debt'],'EBITDA slack',3935.69098-x['end_debt']/3)
        for rate,rec in [(.105,1),(.075,0),(.105,0)]:
            z=replay('WD',part,rate=rate,receipt=rec)
            print(rate,rec,z['lev'],z['end_debt']-3*3935.69098)
        print('robust selection no Jan delay')
        for s in sets:
            if cost(s)<=3600:
                stress=replay(s,part,rate=.105,receipt=0)
                print(s,stress['unused'],stress['lev'],eligible(s,3600,600,stress))
    print('fee threshold', (1+.075)**(180/365)-1)
    print('room vs fee',620/(1+.075)**(180/365)*((1+.075)**(180/365)-1.02))
    print('incremental cash reduction switching WD to W',npv('D')/(cost('D')+npv('D')))
    assert abs(contrib+sum(gaps)-sales*.25)<.01
    assert abs(replay('WD')['peak']-11608.539107)<1e-4
    # Move all cash flows by the same number of months. Later starts receive
    # their first annual cash flow in 2028; FY27 debt excludes those receipts.
    timing=[]
    for m in range(1,13):
        for s in sets:
            if cost(s)>3600:continue
            for rate,rec in [(.075,1),(.105,0)]:
                a=replay(s,start_month=m,rate=rate,receipt=rec)
                timing.append([m,s or 'hold',rate,rec,npv(s)/(1+r)**((m-1)/12),a['unused'],a['end_debt'],a['lev'],eligible(s,3600,600,a)])
    with open('timing.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow(['month','project','rate','receipt_factor','NPV_today','min_unused','year_end_debt','leverage','pass']);out.writerows(timing)
    for t in timing:
        if t[0] in [2,7] and t[1] in ['W','WD']:print(t)
    for rate in [.075,.105]:
        print('best 100% upfront',max([x for x in timing if x[-1] and x[2]==rate],key=lambda x:x[4]))
