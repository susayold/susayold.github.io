"""Frozen V3 committee review. No approval or disbursement pathway."""
import csv,json,math
from itertools import product
from collections import defaultdict
from funding import CASES,ROOT
from credit3 import POOLS,TERMS

PROOF=[
 ('entity','Credit','BCTC riêng, lịch nợ và dòng tiền 13 tuần của bên vay'),
 ('authority','Compliance','KYC, nhóm liên quan, dư địa giới hạn và thẩm quyền'),
 ('priority','Legal','Sở hữu, đăng ký, thứ tự ưu tiên và quyền xử lý'),
 ('stock','Collateral','Kiểm đếm theo SKU, tuổi hàng, giá trị thuần và bảo hiểm'),
 ('rollover','Treasury','Cam kết tái cấp theo ngày và nguồn bù khi chậm hoặc rút kỳ'),
 ('receipts','Operations','Hóa đơn, người mua và tài khoản kiểm soát tiền lô'),
 ('challenge','Risk','Phản biện độc lập, thử vòng 7 tuần và nguồn bù đã kiểm tra')]
def read(name):
    with (ROOT/('v3-'+name+'.csv')).open() as f:
        return list(csv.DictReader(f))
def index(name,*fields):
    rows=read(name)
    d={tuple(r[x] for x in fields):r for r in rows}
    if len(d)!=len(rows): raise ValueError(name)
    return d
def num(r,k):
    v=float(r[k])
    if not math.isfinite(v): raise ValueError(k)
    return v
def build():
    grades=index('grades','case')
    caps=index('capacity','case','line')
    stress=index('stress','case','line','mode')
    keys='case line pool terms'.split()
    quotes=index('prices',*keys)
    signals=defaultdict(dict)
    for k,r in index('watch',*keys,'metric').items():
        signals[k[:-1]][k[-1]]=r['status']
    for case,line in product(CASES,['0','490','500']):
        k=(case,line)
        c=caps[k]
        g=grades[case,]['band']
        shared,down=[num(stress[k+(mode,)],'below') for mode in ('shared','downturn')]
        if not (0<=shared<=1 and 0<=down<=1 and g in ('A','B','C','D')): raise ValueError(k)
        for pool,terms in product(POOLS,TERMS) if line!='0' else [('none','none')]:
            key=k+(pool,terms)
            a=signals[key]
            if set(a)!=set('margin inventory dscr low roll lot pool price documents'.split()) or set(a.values())-{'NA','Clear','Review','Stop'}:
                raise ValueError(key)
            q=quotes[key] if line!='0' else {}
            flags=[]
            if q:
                for test,label in [(g in ('C','D'),'grade'),(num(c,'cap')<int(line),'cap'),
                    (num(c,'dscr')<1.25 or num(q,'dscr')<1.25,'dscr'),
                    (min(num(c,'low'),num(q,'low'))<2200,'low'),
                    (max(num(c,'lot_gap'),num(q,'lot_gap'))>0,'lot'),
                    (num(q,'base')<int(line),'pool'),(num(q,'raroc')<.15 or num(q,'floor')>.095,'price')]:
                    if test: flags.append(label)
                flags.extend(x for x,v in a.items() if x!='documents' and v!='Clear' and x not in flags)
            yield dict(case=case,line=line,pool=pool,terms=terms,band=g,cap=c['cap'],dscr=c['dscr'],
                low=c['low'],lot_gap=c['lot_gap'],shared=shared,down=down,base=q.get('base',''),
                raroc=q.get('raroc',''),floor=q.get('floor',''),flags='+'.join(flags),
                complete='NO_REQUEST' if not q else 'DEFER' if pool=='unverified' else 'RESTRUCTURE' if flags else 'RESUBMIT',
                current='DEFER' if q else 'NO_REQUEST',approved=0,drawable=0)
def decide(rows,case,line,pool,terms,proof):
    if not set(proof)<=set(x[0] for x in PROOF) or any(type(x)!=bool for x in proof.values()):
        raise ValueError('invalid evidence')
    if line==0: pool=terms='none'
    r=rows[case,str(line),pool,terms]
    if line and not all(proof.get(x) for x in ('priority','stock')):
        r=rows[case,str(line),'unverified',terms]
    return dict(r,status=r['complete'] if all(proof.get(x) for x,_,_ in PROOF) else r['current'])
def export():
    data=list(build())
    with (ROOT/'v3-committee.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=data[0]); w.writeheader();w.writerows(data)
    rows={tuple(list(r.values())[:4]):r for r in data}
    r=decide(rows,'Base',500,'unverified','standard',{})
    with (ROOT/'v3-record.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['id','date','status','requested','approved','drawable','proof','owner','required','verified'])
        for code,owner,item in PROOF:
            w.writerow(['MWG-V3-01','2026-12-27',r['status'],r['line'],0,0,code,owner,item,0])
    obj={'proof':PROOF,'rows':{'|'.join(k):[r['cap'],r['dscr'],r['low'],r['lot_gap'],r['shared'],r['down'],r['base'],r['raroc'],r['floor'],r['flags'],r['complete'],r['band']] for k,r in rows.items()}}
    (ROOT/'committee3-data.js').write_text('const docket='+json.dumps(obj,separators=(',',':'),ensure_ascii=False)+';\n')
if __name__=='__main__': export()
