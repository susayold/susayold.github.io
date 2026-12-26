from model import *
assert len(data)==84
assert abs(npv('F')-88.57104)<1e-4
assert abs(npv('W')-143.28358)<1e-4
assert abs(npv('D')-84.60979)<1e-4
assert abs(replay('')['end_debt']-9011.76195)<1e-4
assert abs(replay('',late=10)['unused']+1411.64103)<1e-4
assert abs(replay('WD',.2)['unused']-1011.46089)<1e-4
assert abs(replay('W',start_month=2)['lev']-2.776508)<1e-5
for part,buffer,ans in [(0,0,'WD'),(0,600,'W'),(.2,600,'WD'),(0,1800,'D')]:
 valid=[s for s in sets if eligible(s,3600,buffer,replay(s,part))]
 assert max(valid,key=npv)==ans
for name,n in [('timing',120),('scenarios',48),('paths',1026)]:
 with open(name+'.csv') as f:assert len(list(csv.DictReader(f)))==n
print('PASS')
