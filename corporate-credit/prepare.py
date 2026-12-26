"""Normalize annual tables. Snapshot rows are [symbol,path,label,FY22,FY23,FY24,FY25] in VND million, comma separators removed."""
import json,pandas as pd,numpy as np,sys
raw=json.load(open(sys.argv[1]))
A='';C='cash-flow-statement/';B='balance-sheet/'
def series(sym,p,l):
 vals=[v for s,k,name,*v in raw if (s,k,name)==(sym,p,l)]
 assert len(vals)==1,(sym,p,l)
 return pd.to_numeric(pd.Series(vals[0],index=range(2022,2026)),errors='coerce')/1000
rows=[];reject=[]
for s in sorted({x[0] for x in raw}):
 if s in ('HSG','CMG','HMC'):
  reject.append([s,'different fiscal year' if s!='HMC' else 'incomplete snapshot']);continue
 try:
  rev=series(s,A,'Revenue Revenue Growth')
  ni=series(s,C,'Net Income')
  cfo=series(s,C,'Operating Cash Flow')
  assert (rev>0).all() and ni.notna().all() and np.allclose(cfo,series(s,A,'Operating Cash Flow Operating Cash Flow Growth'),atol=.01)
  assert np.allclose(series(s,C,'Free Cash Flow'),cfo+series(s,C,'Capital Expenditures'),atol=.01,rtol=0)
 except AssertionError as ex:
  print(s,ex);reject.append([s,'missing or reconciliation']);continue
 for y in rev.index:
  rows.append([s,y,rev[y]/rev[2022]*100,ni[y]/rev[y]*100,cfo[y]/rev[y]*100,series(s,C,'Free Cash Flow')[y]/rev[y]*100, int(abs(ni[y]-series(s,A,'Net Income Net Income Growth')[y])>.01)])
pd.DataFrame(rows,columns='symbol year sales_index net_margin cfo_margin fcf_margin ni_scope_flag'.split()).round(7).to_csv('data/panel.csv',index=False)
pd.DataFrame(reject,columns=['symbol','reason']).to_csv('data/holds.csv',index=False)
cols={'sales':(A,'Revenue Revenue Growth'),'gross':(A,'Gross Profit Gross Profit Growth'),'ebit':(A,'Operating Income Operating Income Growth'),'profit':(C,'Net Income'),'cfo':(C,'Operating Cash Flow'),'da':(C,'Depreciation & Amortization'),'capex_signed':(C,'Capital Expenditures'),'interest_paid':(C,'Cash Interest Paid'),'cash':(B,'Cash & Equivalents'),'investments':(B,'Short-Term Investments'),'ar':(B,'Accounts Receivable'),'inventory':(B,'Inventory'),'ap':(B,'Accounts Payable'),'assets':(B,'Total Assets'),'liabilities':(B,'Total Liabilities'),'equity':(B,"Shareholders' Equity"),'debt':(B,'Total Debt')}
m=pd.DataFrame({k:series('MWG',*pair) for k,pair in cols.items()})
m.to_csv('data/mwg.csv',index_label='year')
print(m.T)
