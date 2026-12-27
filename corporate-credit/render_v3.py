"""Refresh the offline research tables after running research.py."""
from pathlib import Path
import json
import csv

root = Path(__file__).resolve().parent
data = {}
for key,name in [('scores','forecast-review'),('checks','period-checks'),('records','review-register'),
                 ('history','mwg-filings')]:
    with (root/(name+'.csv')).open(encoding='utf8') as f:
        data[key] = list(csv.DictReader(f))
payload = json.dumps(data,separators=(',',':')).replace('<',r'\u003c')
(root/'study-data.js').write_text('const studyData = '+payload+';\n',encoding='utf8')
