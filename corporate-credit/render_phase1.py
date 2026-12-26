"""Embed public metadata and aggregate checks so the page works offline."""
from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
data = {}
for name in ('periods', 'sensitivity'):
    with (root/(name+'.csv')).open(encoding='utf8') as f:
        data[name] = list(csv.DictReader(f))
path = root/'index.html'
html = path.read_text(encoding='utf8')
start = '<script type="application/json" id="auditData">'
before, rest = html.split(start)
after = rest.split('</script>',1)[1]
path.write_text(before+start+json.dumps(data, separators=(',',':')).replace('<',r'\u003c')+'</script>'+after,encoding='utf8')
