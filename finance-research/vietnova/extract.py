"""Optional workbook verification. Requires openpyxl and Strategy.xlsx."""
import openpyxl,csv
w=openpyxl.load_workbook('Strategy.xlsx',data_only=True)
rows=list(w['Events'].values)[88:172]
with open('settlements.csv','w',newline='') as f:
 out=csv.writer(f);out.writerow(['day','receipts','net_other','reference_rcf','reference_cash'])
 for r in rows:out.writerow([r[0].date(),r[1],sum(r[2:7]),r[12],r[13]])
assert len(rows)==84
with open('accounts.csv','w',newline='') as f:
 out=csv.writer(f);out.writerow(['id','sales','contribution','target'])
 for i,row in enumerate(list(w['Accounts'].values)[4:14]):out.writerow([i+1,row[1],row[6],row[8]])
