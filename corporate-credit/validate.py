from engine import *
from prepare import compare, require
registry = pd.read_csv(D.parent/"periods.csv")
inputs = pd.read_csv(D/"panel.csv")
require(registry.symbol.is_unique and len(registry)==37, "registry")
require(set(inputs.symbol)==set(registry.loc[registry.status.isin(["dec","review_jan"]), "symbol"]), "sample")
require(inputs.ni_scope_flag.sum()==88, "scope flags changed")
pd.testing.assert_frame_equal(compare(inputs, registry), pd.read_csv(D.parent/"sensitivity.csv"), atol=1e-6, rtol=0)
run()
with sqlite3.connect(':memory:') as c:
 panel=pd.read_csv(D/'panel.csv')
 panel.to_sql('panel',c,index=False)
 agg=pd.read_sql((D.parent/'audit.sql').read_text(),c)
 print(agg);emit('annual',agg)
 assert sum(agg.forecasts)==102 and agg.firms.min()==34
 for col,l in [('mae_cash','cfo_margin'),('mae_profit','net_margin')]:
  assert np.allclose(agg[col][:3],pd.read_csv(R/'peers.csv').groupby('year')['error_'+l].mean()[:3])
# Replay the original FinSight sample separately. Do not combine currencies.
a=pd.read_csv(D/'finsight.csv').query('year in [2024,2025]')
print('FinSight',len(a),(a.Y-a.C).abs().mean(),(a.Y-a.N).abs().mean())
assert len(a)==83 and abs((a.Y-a.C).abs().mean()-3.56)<.01
cycle=365*(m.ar.rolling(2).mean()/m.sales+(m.inventory-m.ap).rolling(2).mean()/(m.sales-m.gross))
assert np.allclose(cycle.tail(2),[46.80,40.34],atol=.005)
assert abs(b.debt/(b.ebit+b.da)-3.34)<.005 and round(b.cfo)==6096
u=pd.read_csv(D/'update.csv').iloc[0]
assert u.cfo/u.net<b.cfo/b.profit
perf=pd.read_csv(R/'statements.csv')
assert len(perf)==15 and perf.gap.abs().max()<.002
for k,v in perf.groupby('scenario'):
 assert np.allclose(v.cash,b.cash+(v.cfo+v.cfi+v.cff).cumsum())
 assert np.allclose(v.cfads-v.service,v.cfo+v.cfi+v.cff)
 assert np.allclose(v.debt,b.debt+v.cff.cumsum())
for name,args in cases.items():
 limit=capacity(args)
 assert 0<=limit<50000
 assert first(*args,limit+.01)['dscr']<P['coverage']
 if limit:assert abs(first(*args,limit)['dscr']-P['coverage'])<1e-7
 assert waterfall(args,P['evidence'])[-1]==0
proof=dict.fromkeys(P['evidence'],True)
assert waterfall(base,proof)[-1]==490 and waterfall(cases['Rollover'],proof)[-1]==0
for key in proof:
 assert waterfall(base,{**proof,key:False})[-1]==0
assert np.all(np.diff(pd.read_csv(R/'simulation.csv').below_target)>=0)
assert pd.read_csv(R/'monthly.csv').shape[0]==60
assert pd.read_csv(R/'grid.csv').shape[0]==338
print('PASS')

# Independent projection from public case anchors vs full FY25 engine.
import finance
for name,args in cases.items():
 for line in (0,250,490,500):
  for old,new in zip(project(name,args,line),finance.statements(finance.CASES[name],line)):
   for key in ('sales','ebit','interest','tax','profit','dwc','cfo','cfi','cff','cash',
               'debt','assets','liabilities','equity','cfads','dscr','service'):
    require(abs(old[key]-new[key])<1e-6, (name,line,key))
print('PASS 60 linked statements x 17 fields')

# Phase 3 benchmark against the original engine and private TTM extract.
import risk
for record in pd.read_csv(R/'rating.csv').itertuples():
 current=risk.HISTORY[record.year]
 require(np.allclose(current,[record.leverage,record.cover,record.conversion,record.fcf_margin],atol=1e-6,rtol=0),'historical ratios')
 require(risk.grade(*current)['score']==record.points,'historical points')
old=pd.read_csv(R/'simulation.csv')
new=pd.read_csv(D.parent/'stress.csv').query("mode=='legacy'")
for old_key,new_key in [('line','line'),('p05','p05'),('p50','median'),('below_target','below_target'),('below_one','below_one'),('gap_freq','year_gap')]:
 require(np.allclose(old[old_key],new[new_key],rtol=0,atol=1e-6),old_key)
require(np.allclose([r['value'] for r in risk.alerts()[:3]],[u.cfo/u.net,u.cfo/u.sales,u.inventory/b.inventory-1]),'TTM signals')
print('PASS legacy Monte Carlo, ratings, TTM')
