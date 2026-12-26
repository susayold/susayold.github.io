"""Phase 4. Hypothetical committee review, no authorization or execution."""
from itertools import product
import json
import finance as f
import risk as r

SCENARIOS = dict(zip(f.CASES, ['Cơ sở','Trả sớm 3,35 ngày','Bán lẻ yếu','Gia hạn 80%',
    'Kết hợp','Chỉ dùng 25% tiền mở kỳ','Chậm thu tuần 5','Tái cấp vốn đến muộn','DSO tăng 3,1 ngày'],strict=True))
POOLS = dict(zip(r.POOLS,['Chưa xác minh','Đã xác minh','Hàng chậm bán','Thanh lý bất lợi'],strict=True))
LINES = (500,490,470)
CHECKS = dict(entity='Báo cáo riêng, tiền tự do và lịch thu chi 13 tuần đã đối chiếu',
              lien='Quyền xử lý và thứ tự ưu tiên đã xác nhận',
              stock='Kiểm kê, tuổi hàng và giá trị đủ chuẩn đã xác nhận',
              funding='Lịch đáo hạn và cam kết tái cấp đã xác nhận',
              review='Đã giải trình các cảnh báo và phản biện kịch bản bất lợi')
REASONS = dict(DSCR='DSCR dưới 1,20×',CASH='Tiền dưới sàn 2.000 tỷ',
               BASE='Cơ sở bảo đảm thấp hơn khoản đề xuất',PRICE='RAROC dưới 15%',
               DOC='Thiếu bằng chứng hoặc chưa đóng rà soát')


def metrics(scenario,line,pool):
    if scenario not in SCENARIOS or line not in LINES or pool not in POOLS:
        raise ValueError('outside decision matrix')
    a=f.assess(f.CASES[scenario],line)
    q=r.price(line,pool=pool)
    return dict(scenario=scenario,line=line,pool=pool,dscr=a['coverage'],low=a['low'],
                gap=a['gap'],base=q['base'],floor=q['floor'],raroc=q['raroc'],
                el=q['el'],room=a['room'])


def decision(row,proof):
    if set(proof)!=set(CHECKS) or any(type(v) is not bool for v in proof.values()):
        raise ValueError('explicit Boolean checklist required')
    secured=proof['lien'] and proof['stock']
    x=metrics(row['scenario'],row['line'],row['pool'] if secured else 'unverified')
    flags=[k for k,hit in [('DSCR',x['dscr']<f.COVER),('CASH',x['low']<f.FLOOR),
            ('BASE',x['base']<x['line']),('PRICE',x['raroc']<.15),
            ('DOC',not all(proof.values()))] if hit]
    status='DEFER' if 'DOC' in flags or x['pool']=='unverified' else ('RESTRUCTURE' if flags else 'RESUBMIT')
    return dict(**x,reasons='|'.join(flags),status=status,approved=0,drawable=0)


def export():
    matrix=[metrics(*a) for a in product(SCENARIOS,LINES,POOLS)]
    tests=[decision(x,dict.fromkeys(CHECKS,True)) for x in matrix]
    f.write('committee-scenarios.csv',tests)
    f.write('committee-record.csv',[decision(matrix[0],dict.fromkeys(CHECKS,False))])
    payload=dict(cases=SCENARIOS,pools=POOLS,checks=CHECKS,reasons=REASONS,rows=matrix)
    (f.ROOT/'decision-data.js').write_text('const decisionData='+json.dumps(payload,ensure_ascii=False,separators=(',',':'))+'\n')


if __name__=='__main__':
    export()
