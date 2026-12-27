"""Phase 3. Illustrative credit policy, never a calibrated PD or a lending decision."""
from math import isfinite, sqrt
from itertools import product
import numpy as np
import finance as f

# Rounded published ratios. None means that an input is not usable.
HISTORY = {2022:(1.8078444,5.0244045,1.9455512,2.631794),
           2023:(6.7276709,.3038527,20.4917248,2.4623345),
           2024:(3.9016941,3.5773336,2.2884565,6.1139754),
           2025:(3.3383531,5.0663098,.8667009,3.3397941)}
LINES = (0,250,490,500)
MODES = ('legacy','independent','extended','downturn')
N, SEED = 20000, 26122026


def grade(leverage, cover, conversion, fcf_pct, loss=False):
    values=(leverage,cover,conversion,fcf_pct)
    if any(x is None or not isfinite(x) for x in values) or leverage<0:
        return dict(score=None,band='Incomplete',reason='verify inputs')
    points=(int(leverage>3)+int(leverage>4),int(cover<4)+int(cover<2),
            2 if loss else int(conversion<1)+int(conversion<.8),
            int(fcf_pct<2)+int(fcf_pct<0))
    score=sum(points)
    band='Review' if score>=4 else 'Watch' if score>=2 else 'Routine'
    override=cover<1 or loss
    return dict(leverage=leverage,cover=cover,conversion=conversion,fcf_pct=fcf_pct,
                debt_pts=points[0],interest_pts=points[1],cash_pts=points[2],fcf_pts=points[3],
                score=score,raw=band,band='Review' if override else band,
                reason='coverage/loss' if override else 'score')


def ratings():
    rows=[dict(period=str(y),**grade(*xs)) for y,xs in HISTORY.items()]
    for name in ('Base','Supplier','Retail','Rollover','Combined','Receivables'):
        x=f.statements(f.CASES[name])[0]
        result=grade(x['debt']/(x['ebit']+x['da']),
                x['ebit']/x['interest'],x['cfo']/x['profit'] if x['profit'] else 0,
                (x['cfo']-x['capex'])/x['sales']*100,x['profit']<=0)
        if x['dscr']<f.COVER or f.assess(f.CASES[name])['gap']>0:
            result.update(band='Review',reason='debt service/liquidity')
        rows.append(dict(period='2026F '+name,**result))
    return rows


def shocks(mode,n=N,seed=SEED):
    if mode not in MODES:
        raise ValueError('mode')
    rng=np.random.default_rng(seed)
    z,*u=rng.standard_normal((9,n))
    def shared():
        if mode=='independent':
            return rng.permutation(z)
        return z-(mode=='downturn')
    g=np.clip(.08+.04*shared()+.03*u[0],-.2,.3)
    margin=np.clip(.004*shared()+.003*u[1],-.02,.02)
    dio=np.clip(-2*shared()+2*u[2],-10,15)
    early=-np.clip(shared()+1.5*u[3],-8,8)
    roll=np.clip(.95+.025*shared()+.02*u[4],.7,1)
    rate=np.clip(.05-.004*shared()+.005*u[5],.02,.10)
    dso=np.clip(-.35*shared()+.45*u[6],-.5,4)
    delay=np.clip(.2-.22*shared()+.22*u[7],0,1)
    if mode=='legacy':
        dso,delay=np.zeros(n),np.zeros(n)
    return g,margin,dio,early,roll,rate,dso,delay


def paths(inputs,line):
    """Vectorized equivalent of Phase 2 at full opening cash and on-time refinancing."""
    g,margin,dio,early,roll,rate,dso,delay=inputs
    sales=f.SALES*(1+g)
    cost=f.COST*(1+g)
    wc=f.WC*g+cost*(dio+early)/365+sales*dso/365
    ebit=f.EBIT*(1+g)+sales*margin
    interest=f.DEBT*rate+line*f.COUPON
    tax=np.maximum(0,ebit-interest)*f.TAX
    capex=sales*.009
    operating=ebit+f.DA-wc
    cfads=operating-tax-capex
    service=interest+line+f.DEBT*(1-roll)
    receipts=sales-f.AR*g-sales*dso/365
    low=np.full_like(sales,f.CASH,dtype=float)
    for w in range(1,53):
        m=sum(t<w for t in f.MONTH_END)
        prior=f.MONTH_END[m-1] if m else 0
        season=f.SEASON[m]+(f.SEASON[m+1]-f.SEASON[m])*(w-prior)/(f.MONTH_END[m]-prior)
        bal=f.CASH+operating*w/52-season-tax*(w//13)/4-(interest+capex)*(m+(w in f.MONTH_END))/12
        if w==5:
            bal-=delay*receipts/52
        if w==52:
            bal-=line+f.DEBT*(1-roll)
        low=np.minimum(low,bal)
    if not np.allclose(bal,f.CASH+cfads-service,rtol=0,atol=1e-7):
        raise ArithmeticError('cash reconciliation')
    return cfads/service,np.maximum(0,f.FLOOR-low),np.maximum(0,f.FLOOR-bal)


def simulation():
    rows=[]
    for mode in MODES:
        draws=shocks(mode)
        results={line:paths(draws,line) for line in LINES}
        ref=(results[500][0]<f.COVER).astype(float)
        for line,(dscr,gap,end) in results.items():
            breach=(dscr<f.COVER).astype(float)
            diff=ref-breach
            rows.append(dict(mode=mode,line=line,n=N,p05=np.percentile(dscr,5),
                median=np.median(dscr),below_target=breach.mean(),below_one=(dscr<1).mean(),
                se=breach.std(ddof=1)/sqrt(N),weekly_gap=(gap>0).mean(),year_gap=(end>0).mean(),
                missed=((gap>0)&(end==0)).mean(),joint=((gap>0)&(dscr<f.COVER)).mean(),
                tail_mean=np.sort(gap)[-N//20:].mean(),paired_delta=diff.mean(),
                paired_se=diff.std(ddof=1)/sqrt(N)))
    return rows


# eligibility, haircut on liquidation, workout expenses, lag years, priority proven
POOLS={'unverified':(1,.25,.10,1,False),'verified':(1,.25,.10,1,True),
       'aged':(.85,.4,.12,1.5,True),'severe':(.7,.6,.15,2,True)}


def price(line=500,util=1,ccf=.5,pd=.012,pool='unverified',coupon=.095,capital=.10):
    if (not 0<line<=500 or not 0<util<=1 or not 0<=ccf<=1 or not 0<=pd<=1
            or not 0<=coupon<=1 or not 0<capital<=1 or pool not in POOLS):
        raise ValueError('pricing assumptions')
    eligible,haircut,expense,lag,verified=POOLS[pool]
    drawn=line*util
    unused=line-drawn
    ead=drawn+ccf*unused
    gross_pool=818*eligible
    base=gross_pool*.6 if verified else 0.
    discounted=gross_pool*(1-haircut)*(1-expense)/1.10**lag if verified else 0.
    recovery=min(.90*ead,discounted)  # 10% residual risk policy assumption
    lgd=1-recovery/ead
    loss=pd*lgd*ead
    equity=capital*ead
    # All-in hurdle at full use before loss: 6.5% + 0.7% + 10% x 15%.
    ftp=.065*drawn
    operating=.007*line
    fee=.003*unused
    net=coupon*drawn+fee-ftp-operating-loss
    floor=(ftp+operating+loss+.15*equity-fee)/drawn
    # Retest full commitment at the indicative rate; no forecast of utilization.
    x=f.statements(f.Case(),line)[0]
    new_interest=x['interest']+(floor-f.COUPON)*line
    new_tax=max(0,x['ebit']-new_interest)*f.TAX
    ratio=(x['cfads']+x['tax']-new_tax)/(new_interest+x['principal'])
    return dict(line=line,util=util,ccf=ccf,pd=pd,pool=pool,coupon=coupon,drawn=drawn,
                ead=ead,base=base,discounted=discounted,recovery=recovery,lgd=lgd,el=loss,ftp=ftp,opex=operating,
                fee=fee,capital=equity,raroc=net/equity,floor=floor,profit_above_hurdle=net-.15*equity,
                repriced_dscr=ratio,base_pass=base>=line,price_pass=coupon>=floor,drawable=0)


def prices():
    return [price(*a) for a in product([490,500],[.6,.8,1],[0,.5,1],[.006,.012,.024],POOLS)]


# Indicative review rules. Deadline measured in working days from observation.
RULES=[
 ('conversion','lt',.8,'Credit',2,'Đối chiếu lợi nhuận và thu tiền','Giải trình và cập nhật dòng tiền'),
 ('cfo_margin','lt',.02,'FP&A',3,'Cập nhật dự báo 13 tuần','Đối chiếu sao kê và dự báo'),
 ('inventory_growth','gt',.2,'Collateral',5,'Kiểm kê và đối chiếu tuổi hàng','Xác nhận giá trị đủ chuẩn'),
 ('dscr','lt',1.2,'Credit',0,'Dừng và tính lại trần','Thẩm định lại lịch nợ'),
 ('low','lt',2000,'Treasury',0,'Xác nhận nguồn bù','Kiểm tra số dư sau bù'),
 ('roll','lt',.95,'RM',1,'Rà cam kết tái cấp','Xác nhận ngày nhận tiền'),
 ('documents','lt',1,'Legal',0,'Giữ lệnh dừng rút','Kiểm tra đủ bốn chứng từ')]


def monitor(data):
    rows=[]
    for key,op,threshold,owner,days,action,close in RULES:
        value=data.get(key)
        missing=type(value) not in (int,float) or not isfinite(value)
        if not missing and ((key=='roll' and not 0<=value<=1) or
                            (key=='documents' and value not in (0,1)) or
                            (key=='inventory_growth' and value < -1)):
            raise ValueError(key)
        hit=missing or (value<threshold if op=='lt' else value>threshold)
        status='Missing' if missing else ('Stop' if days==0 else 'Review') if hit else 'Clear'
        rows.append(dict(metric=key,value=value,op=op,threshold=threshold,status=status,
                         owner=owner,days=days,action='Bổ sung dữ liệu' if missing else action,close=close))
    return rows


def alerts():
    rows=[]
    for name,c in f.CASES.items():
        a=f.assess(c,500)
        data=dict(conversion=2431.695/11179.992,cfo_margin=2431.695/190147.526,
                  inventory_growth=35053.804/27266.852-1,dscr=a['coverage'],low=a['low'],
                  roll=0 if c.late else c.roll,documents=0)
        rows.extend(dict(scenario=name,source='TTM_2026_09' if i<3 else 'case',
                         **row) for i,row in enumerate(monitor(data)))
    return rows


if __name__=='__main__':
    for name,fn in [('grades',ratings),('stress',simulation),('pricing',prices),('watch',alerts)]:
        f.write(name+'.csv',fn())
