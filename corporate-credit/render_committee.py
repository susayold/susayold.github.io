from committee import SCENARIOS,POOLS,CHECKS,export
from finance import ROOT

def menu(id,label,options):
    return f'<label>{label}<select id="{id}">'+''.join(f'<option value="{k}">{v}</option>' for k,v in options.items())+'</select></label>'

def render():
    export()
    p=ROOT/'index.html'
    s=p.read_text()
    start=s.index('<section id="m12">')
    end=s.index('<h3>Cơ sở phương pháp</h3>',start)
    box=''.join(f'<label><input type="checkbox" id="cp-{k}"> {v}</label>' for k,v in CHECKS.items())
    s=s[:start]+f'''<section id="m12"><small>MODULE 12　/　12 · PHASE 4</small>
<h2>Hội đồng nên quyết định thế nào?</h2>
<p class="lead">Hoãn đề nghị 500 tỷ trong 12 tháng. Khoản 490 tỷ chỉ là trần kỹ thuật giả định. Chưa xác minh quyền xử lý hàng và nguồn trả nợ theo pháp nhân, số tiền được rút là 0.</p>
<div class="buttons"><a href="Credit-Approval-Memo.pdf">Tờ trình tín dụng ↓</a><a href="Credit-Research-V2.pdf">Báo cáo tổng hợp ↓</a></div>
<h3>Phản biện phương án giảm còn 490 tỷ</h3>
<p>Nếu quyền bảo đảm đã xác minh, 490 tỷ có thể nằm trong cơ sở vay. Nhưng khi chỉ tái cấp 80%, dòng tiền vẫn không đủ. Nếu thu chậm thêm 3,1 ngày, cần kiểm tra lại ở mức 470 tỷ. Mức nhỏ hơn không giải quyết việc thiếu chứng từ.</p>
<div class="interactive finance panel">
<small>PHIÊN THỬ ĐỘC LẬP · KHÔNG LƯU HỒ SƠ</small>
<p>Rút đủ, lãi 9,50%, PD giả định 1,20%. Các lựa chọn ở module trước không tự chuyển sang đây.</p>
{menu('panelCase','Tình huống trình lại',SCENARIOS)}
<div class="riskInputs">{menu('panelLine','Khoản đề xuất (tỷ)',dict(zip([500,490,470],[500,490,470])))}{menu('panelPool','Giả định về hàng',POOLS)}</div>
<fieldset><legend>Giả sử đã có bằng chứng</legend>{box}</fieldset>
<div aria-live="polite"><h3 id="panelStatus"></h3><p id="panelBasis"></p><p id="panelReasons"></p></div>
<div class="overflow" id="panelValues"></div><button id="panelReset">Về hồ sơ ban đầu</button></div>
<aside>Đánh dấu chỉ thay đổi tình huống mô phỏng. Hồ sơ gốc vẫn hoãn. Không có biểu quyết, chữ ký, hợp đồng hay quyền giải ngân được tạo trên trang.</aside>
<h3>Trình lại và kiểm soát sau quyết định</h3>
<p>RM bổ sung hồ sơ. Tín dụng kiểm tra dòng tiền và phản biện độc lập. Pháp chế và bộ phận tài sản kiểm tra quyền ưu tiên, kiểm kê. Nếu có quyết định mới, vận hành phải đối chiếu thời hạn hiệu lực, hợp đồng và mọi điều kiện trước rút. Sai khác hoặc hết hạn thì dừng và trình lại.</p>
<a class="src" href="committee-record.csv">Kết luận gốc ↓</a><a class="src" href="committee-scenarios.csv">108 tình huống giả định đủ hồ sơ ↓</a><a class="src" href="https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/PHASE4.md">Quy trình và giới hạn ↗</a>
''' +s[end:]
    s=s.replace('V2.0 · PHASE 3','V2.0 · PHASE 4').replace('12　Biên bản','12　Hội đồng').replace('style.css?v=phase3','style.css?v=phase4')
    a=s.index('<div class="buttons">')
    b=s.index('</div>',a)
    s=s[:a]+'''<div class="buttons"><a href="#m12">Thử trình hội đồng</a><a href="Credit-Approval-Memo.pdf">Credit Approval Memo ↓</a><a href="Credit-Research-V2.pdf">Báo cáo V2.0 ↓</a><a href="#m7">Thử hạn mức</a><a href="sources.csv">Nguồn số liệu ↓</a>'''+s[b:]
    if 'decision-ui.js' not in s:
        s=s.replace('</html>','<script src="decision-data.js?v=4"></script><script src="decision-ui.js?v=4"></script></html>')
    p.write_text(s)

if __name__=='__main__':
    render()
