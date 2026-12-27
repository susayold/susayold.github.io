"""Phase 3: separate borrower, facility, pricing and observation records."""
from itertools import product
from math import isfinite, ceil
import csv
import funding as f

PD={'A':.006,'B':.012,'C':.024,'D':.048}
# Eligibility after inventory screens, liquidation markdown, cost, years to recover.
POOLS={'unverified':(0,.25,.10,1),'verified':(1,.25,.10,1),
       'aged':(.85,.40,.12,1.5),'severe':(.70,.60,.15,2)}
# PD multiplier, allocated capital / EAD, utilization, CCF
TERMS={'standard':(1,.10,1,.50),'stress':(2,.15,1,.50),
       'partial':(1,.10,.60,.50),'full_ccf':(1,.10,.60,1)}
T=13/52
QUOTE=.095
HURDLE=.15


def finite(v):
    return type(v) in (float,int) and isfinite(v)


def borrower(p,governance='unknown',transfer='unknown'):
    for item in (governance,transfer):
        if item not in ('unknown','verified','adverse'):
            raise ValueError('evidence')
    # No new facility, no collateral mitigation in obligor rating.
    a,w=f.simulate(p,0,1)
    x=a[0]
    lev=max(0,x['debt'])/(x['ebit']+x['da']) if x['ebit']+x['da']>0 else None
    ic=x['ebit']/x['interest']
    margin=x['cfo']/x['sales']
    share=max(f.SALES)/sum(f.SALES)
    points=dict(leverage=2 if lev is None else int(lev>3)+int(lev>4),
                cover=int(ic<4)+int(ic<2),cash=int(margin<.02)+int(margin<0),
                concentration=int(share>.60),management=int(governance=='adverse'),
                group=int(transfer=='adverse'))
    score=sum(points.values())
    raw='ABCD'[sum(score>=t for t in (2,4,6))]
    low=min(w[0]['opening'],*(r['closing'] for r in w))
    flags=[]
    if x['profit']<=0 or ic<1: flags.append('earnings')
    if x['dscr']<1.2: flags.append('existing_DSCR')
    if low<2000: flags.append('existing_cash')
    if 'adverse' in (governance,transfer): flags.append('qualitative')
    missing='unknown' in (governance,transfer)
    buffer=x['dscr']<1.25 or low<2200
    band='D' if flags else 'C' if buffer else max(raw,'B' if missing else 'A')
    return dict(lev=lev,ic=ic,cfo_pct=margin*100,share=share,**points,score=score,
                governance=governance,transfer=transfer,provisional=missing,raw=raw,band=band,
                reason='+'.join(flags) or ('existing_buffer' if buffer else 'evidence_floor' if band!=raw else 'score'),
                pd_year=PD[band],existing_dscr=x['dscr'],existing_low=low)


def quote(p,line,pool,terms,*,annual=None):
    if not finite(line) or not 0<line<=500 or pool not in POOLS or terms not in TERMS:
        raise ValueError('pricing grid')
    if annual is None:
        annual=borrower(p)['pd_year']
    if not finite(annual) or not 0<=annual<=1:
        raise ValueError('annual PD')
    mult,k,u,ccf=TERMS[terms]
    elig,cut,cost,lag=POOLS[pool]
    annual=min(1,annual*mult)
    pd_term=1-(1-annual)**T
    drawn=line*u
    unused=line-drawn
    ead=drawn+ccf*unused
    # Overlapping ineligible stock is removed once.
    eligible=818*min(1-p.slow,elig)
    base=eligible*.6
    pv=eligible*(1-cut)*(1-cost)/1.10**lag
    recovery=min(.9*ead,pv)
    lgd=1-recovery/ead
    loss=pd_term*(ead-recovery)
    capital=k*ead
    ftp=drawn*.065*T
    costs=line*.007*T
    fees=unused*.003*T
    net=QUOTE*drawn*T+fees-ftp-costs-loss
    raroc=net/(capital*T)
    floor=(ftp+costs+loss+capital*HURDLE*T-fees)/(drawn*T)
    # Retest entire commitment. The sensitivity on average usage is lender-side only.
    offered=max(QUOTE,ceil(floor*10000)/10000)
    a,w=f.simulate(p,line,1,coupon_rate=offered)
    low=min(w[0]['opening'],*(r['closing'] for r in w))
    x=a[0]
    return dict(line=line,pool=pool,terms=terms,pd_year=annual,pd_term=pd_term,util=u,ccf=ccf,
        ead=ead,base=base,pv=pv,recovery=recovery,lgd=lgd,el=loss,capital=capital,ftp=ftp,
        opex=costs,fees=fees,net=net,raroc=raroc,floor=floor,offered=offered,price_ok=raroc>=HURDLE,
        base_ok=base>=line,dscr=x['dscr'],low=low,lot_gap=x['lot_gap'],
        buffer_ok=x['dscr']>=1.25 and low>=2200 and x['lot_gap']==0,drawable=0)


# Trigger, review owner, days, action and required evidence.
RULES={
 'margin':('Credit',2,'Đối chiếu CFO','Bảng thu và sao kê'),
 'inventory':('Collateral',5,'Rà hàng chậm bán','Biên bản kiểm kê'),
 'dscr':('Credit',0,'Dừng trình và tính lại','Lịch nợ và CFADS mới'),
 'low':('Treasury',0,'Xác nhận nguồn bù','Số dư và ngày tiền về'),
 'roll':('RM',1,'Kiểm tra tái cấp','Cam kết và ngày giải ngân'),
 'lot':('Collections',0,'Khóa rút tiếp','Chứng từ thu tiền lô'),
 'pool':('Legal',0,'Rà quyền ưu tiên','Đăng ký và giá trị đủ chuẩn'),
 'price':('Pricing',1,'Rà giá và chi phí','Bảng tính đạt hurdle'),
 'documents':('Legal',0,'Giữ lệnh dừng','Hồ sơ pháp nhân và kiểm soát tiền')}


def alerts(values,line,required):
    if not finite(line) or not 0<=line<=500 or (required is not None and
        (not finite(required) or not 0<=required<=1)):
        raise ValueError('monitor context')
    result=[]
    for key,(owner,days,action,evidence) in RULES.items():
        v=values.get(key)
        state='Missing'
        if line==0 and key in ('lot','pool','price','documents'):
            state='NA'
        elif v is not None:
            if (not finite(v) or (key=='roll' and not 0<=v<=1) or
                (key=='documents' and v not in (0,1)) or (key=='inventory' and v < -1)
                or (key in ('pool','lot') and v<0)):
                raise ValueError(key)
            hit=dict(margin=v<.02,inventory=v>.20,dscr=v<1.2,low=v<2000,
                     roll=required is None or v<(required or 0),lot=v>0,pool=v<line,
                     price=v<HURDLE,documents=v==0)[key]
            buffer=(key=='dscr' and v<1.25) or (key=='low' and v<2200)
            state=('Stop' if days==0 else 'Review') if hit else 'Review' if buffer else 'Clear'
        result.append(dict(metric=key,value=v,status=state,owner=owner,days=days,
                           action=action if state!='Missing' else 'Bổ sung số liệu',evidence=evidence))
    return result


def transition(state,target,actor,*,owner,evidence='',clear=False):
    allowed={'Open':['Investigating'],'Investigating':['Pending'],'Pending':['Closed','Investigating'],
             'Closed':['Open']}
    if state not in allowed or target not in allowed[state] or not actor.strip() or not owner.strip():
        raise ValueError('transition')
    if target in ('Pending','Closed') and not evidence.strip():
        raise ValueError('evidence')
    if target=='Closed' and (actor.casefold().strip()==owner.casefold().strip() or clear is not True):
        raise ValueError('independent review')
    return target


def backtest(path):
    with open(path) as stream:
        rows=list(csv.DictReader(stream))
    vals={(r['symbol'],int(r['year'])):float(r['cfo_margin']) for r in rows}
    if len(vals)!=len(rows) or len(vals)!=136 or len({s for s,y in vals})!=34 or any(
        y not in range(2022,2026) or not isfinite(v) for (s,y),v in vals.items()):
        raise ValueError('panel')
    for threshold,year in product((0,2,4),(2023,2024,2025,0)):
        pairs=[(v<threshold,vals[s,y+1]<0) for (s,y),v in vals.items()
               if y<2025 and year in (0,y+1)]
        tp,fp,fn,tn=[pairs.count(k) for k in [(1,1),(1,0),(0,1),(0,0)]]
        yield dict(threshold=threshold,target=year or 'all',n=len(pairs),tp=tp,fp=fp,fn=fn,tn=tn,
            recall=tp/(tp+fn) if tp+fn else None,precision=tp/(tp+fp) if tp+fp else None,
            fpr=fp/(fp+tn) if fp+tn else None,prevalence=(tp+fn)/len(pairs))


def export():
    f.write('v3-evidence.csv',[dict(case=name,**borrower(p,g,t))
        for name,p in f.CASES.items() for g,t in product(('unknown','verified','adverse'),repeat=2)])
    grades,prices,watch=[],[],[]
    for name,p in f.CASES.items():
        g=borrower(p)
        grades.append(dict(case=name,**g))
        for line in (0,490,500):
            a,w=f.simulate(p,line,1)
            x=a[0]
            req=f.boundary(p,line)
            for pool,terms in product(POOLS,TERMS) if line else [('none','none')]:
                q=quote(p,line,pool,terms,annual=g['pd_year']) if line else {}
                if line:
                    prices.append(dict(case=name,**q))
                vals=dict(margin=x['cfo']/x['sales'],inventory=x['stock']/f.B['inventory']-1,
                    dscr=x['dscr'],low=min(w[0]['opening'],*(r['closing'] for r in w)),roll=p.roll,
                    lot=x['lot_gap'],pool=q.get('base'),price=q.get('raroc'),documents=0)
                for row in alerts(vals,line,None if req is None else req/100):
                    watch.append(dict(case=name,line=line,pool=pool,terms=terms,**row))
    for k,rows in [('grades',grades),('prices',prices),('watch',watch)]:
        f.write('v3-'+k+'.csv',rows)


if __name__=='__main__':
    import sys
    export()
    if len(sys.argv)>1:
        f.write('v3-alert-validation.csv',list(backtest(sys.argv[1])))
