"""Check public files and independently reconcile the historical aggregates."""
import csv
import json
import math
from pathlib import Path
import re
import sys

base = Path(__file__).resolve().parent
project = sys.argv[1]
root = base / project
assert project in ('crdpi','home-credit')

def read(path):
    with (root/path).open(encoding="utf-8-sig") as src:
        return list(csv.DictReader(src))

def rows(path):
    return json.loads((root/path).read_text())

for path in root.rglob('*'):
    if path.is_dir():
        continue
    assert not path.is_symlink()
    assert path.suffix in {'.md','.json','.csv','.py','.txt','.yaml'} or path.name in {'Dockerfile','.gitignore','.dockerignore'}, path
    body=path.read_text(encoding='utf-8-sig')
    assert not re.search(r'(?i)drive\.google|git-lfs.github|/Users/|/home/|github_pat_|ghp_\w{26}|AKIA[A-Z0-9]{16}|BEGIN .*PRIVATE KEY|[\w.+-]+@[\w.-]+\.\w+|\b0[35789]\d{8}\b',body),path
    if path.suffix=='.csv':
        table=read(path)
        assert 0<len(table)<=100, path
        assert not set(k.lower() for k in table[0]) & {'sk_id_curr','loan_id','account_id','member_id','customer_id','phone','email','target'},path
    if path.suffix=='.md':
        for link in re.findall(r'\]\(([^)]+)\)',body):
            if not link.startswith('https://'):
                assert (path.parent/link).exists(),(path,link)

if project=='crdpi':
    q=read('block-e/E5_PERFORMANCE_CALIBRATION/quarterly_performance.csv')
    assert len(q)==8 and len({x['window_id'] for x in q})==8
    oot=[x for x in q if x['window_id'].startswith('2017')]
    assert sum(int(x['account_count']) for x in oot)==44221
    assert sum(int(x['bad_count']) for x in oot)==5892
    for x in q:
        assert int(x['account_count'])==int(x['bad_count'])+int(x['good_count'])
    alerts=read('block-e/E8_KRI_GOVERNANCE/alert_log_PATCHED.csv')
    assert len({x['alert_id'] for x in alerts})==21
    assert not rows('block-e/E9_FINAL/BLOCK_E_DECISION_PATCHED.json')['production_authorized']
    folder,lab='ops_lab','mlops'
else:
    bands=read('outputs/final/decision_bands.csv')
    assert sum(int(x['customers']) for x in bands)==61504
    assert sum(int(x['defaults']) for x in bands)==5763
    for row in bands:
        assert abs(int(row['defaults'])/int(row['customers'])-float(row['default_rate']))<1e-6
    models=read('outputs/final/model_comparison.csv')
    champion=next(x for x in models if x['model_name']=='LightGBM v3')
    assert math.isclose(float(champion['roc_auc']),.790659)
    assert math.isclose(float(champion['brier_score']),.074275)
    assert rows('advanced/report.json')['population']=='synthetic'
    folder,lab='advanced','advanced'
assert rows(folder+'/report.json')==json.loads((base.parent/'labs'/lab/'report.json').read_text())
print(project, 'aggregate reconciliation, links and public data checks passed')
