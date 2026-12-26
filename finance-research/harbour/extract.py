"""Optional: regenerate analytical inputs from the original cached workbook."""
import csv,openpyxl
from openpyxl.utils.datetime import from_excel
w=openpyxl.load_workbook('Harbour.xlsx',data_only=True)
def write(name,header,rows):
 with open(name+'.csv','w',newline='') as f:
  c=csv.writer(f);c.writerow(header.split());c.writerows(rows)
write('markets','date VND_USD EUR_USD diesel_USD_gal',[[from_excel(a).date(),b,c,e] for a,b,c,d,e,*_ in list(w['Markets'].values)[4:]])
write('flows','day local_receipts usd_in usd_due eur_due gallons payroll port optional tax principal coupon',[[r[1],*r[3:]] for r in list(w['Flows'].values)[4:]])
write('cases','case usd eur fuel delay access shock',[r[:7] for r in list(w['Cases'].values)[4:]])
