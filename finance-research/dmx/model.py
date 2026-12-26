"""DMX. VND billion except price. Standard-library Python 3.
Inputs transcribed from DMX.xlsx blob 138c785c60e5c4673971e5288624ee9eea702f6f.
Forecast rows 5,10,11,16,31. Value 10:13. Changes are partial sensitivities."""
import csv
sales=[135585,144502.95,153509.68985,162211.92934,170296.26063,178002.43906]
ebit=[13764.65088,14001.0557,14025.35541,14121.82929,14286.60615,14539.08919]
da=[336.18912,449.2393,558.06513,639.45628,699.46479,769.12057]
capex=[677.925,775.31475,826.04845,861.65965,898.4813,933.2122]
wc=[20471.47767,21560.63194,22314.00029,23282.96706,24129.81372,25261.71601]
flows=[ebit[i]*.8+da[i]-capex[i]-wc[i]+wc[i-1] for i in range(1,6)]
shares=1267.722
w=.12352
def bridge(rec=.85):return 12991.66092+20414.24473*rec-17429.11432+371.15906
def price(rate=w,g=.03,shift=0,roc=None,rec=.85):
    cf=[f+.8*shift*s for f,s in zip(flows,sales[1:])]
    tail=cf[-1] if roc is None else .8*(ebit[-1]+shift*sales[-1])*(1-g/roc)
    ev=sum(x/(1+rate)**i for i,x in enumerate(cf,1))+tail*(1+g)/(rate-g)/(1+rate)**5
    return (ev+bridge(rec))*1000/shares
def reverse(**kw):
    return 100*(80000-price(**kw))/(price(shift=.01,**kw)-price(**kw))
def multiple(m):return (14100.84*m+bridge())*1000/shares
if __name__=='__main__':
    assert max(abs(a-b) for a,b in zip(flows,[9785.61484,10198.93266,10106.29329,10383.42175,10335.27744]))<.001
    for kw,target in [({},89195.82998),({'roc':w},81775.88988),({'shift':.01},99709.26867)]:
        assert abs(price(**kw)-target)<.01
    print('FCFF',flows)
    for r in [None,.18,w,.10]:
        print('RONIC, price, reverse bps, price -50bps',r,price(roc=r),reverse(roc=r),price(roc=r,shift=-.005))
    print('recognition threshold',.85+(80000-price(roc=w))*shares/1000/20414.24473,price(roc=w,rec=.7))
    for m in [11.47,13.71,17.38]:print(m,multiple(m*.75),multiple(m*.55))
    print('PE,EV/EBITDA',80000*shares/1000/10383.19703,(80000*shares/1000-bridge())/14100.84)
    with open('sensitivity.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow(['WACC','growth','base_VND','RONIC_equal_WACC_VND'])
        for r in [.11352,w,.13352]:
            for g in [.02,.03,.04]:
                row=[r,g,round(price(r,g)),round(price(r,g,roc=r))]
                print(row);out.writerow(row)
