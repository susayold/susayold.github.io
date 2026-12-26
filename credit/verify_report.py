"""Compare a fresh run to the published numerical evidence."""
from pathlib import Path
import math
import json
import sys

def match(x,y):
    if isinstance(x,dict):
        assert x.keys()==y.keys()
        for k in x:
            match(x[k],y[k])
    elif isinstance(x,list):
        assert len(x)==len(y)
        for a,b in zip(x,y):
            match(a,b)
    elif type(x) is float:
        assert math.isclose(x,y,abs_tol=1e-5), (x,y)
    else:
        assert x==y

path=Path(__file__).resolve().parent.parent/'labs'/sys.argv[1]/'report.json'
match(json.loads(path.read_text()),json.loads(Path('report.json').read_text()))
print('Rebuilt report matches the public dashboard.')
