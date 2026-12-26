"""Embed only aggregate risk results, in a separate offline script."""
from pathlib import Path
import json
import risk as r
from finance import ROOT

def compact(row):
    return {k:round(float(v),10) if isinstance(v,float) else v for k,v in row.items()}

data=dict(grades=r.ratings(),stress=[compact(x) for x in r.simulation()],
          prices=[[round(x[k],8) for k in ('ead','base','lgd','el','raroc','floor','profit_above_hurdle','repriced_dscr','recovery')] for x in r.prices()],
          watch=[[round(x['value'],8),x['status']] for x in r.alerts()],rules=r.RULES)
(ROOT/'risk-data.js').write_text('const creditRisk='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')
src='https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/'
def section(n,title,content):
    return f'<section id="m{n}"><small>MODULE {n:02}　/　12 · PHASE 3</small><h2>{title}</h2>{content}<a class="src" href="{src}PHASE3.md">Giả định và kiểm thử ↗</a></section>'

def menu(key,label,options,default=0):
    return '<label>'+label+f'<select id="{key}">'+''.join(f'<option value="{i}"'+(' selected' if i==default else '')+'>'+x+'</option>' for i,x in enumerate(options))+'</select></label>'

cases=['Cơ sở','Trả sớm 3,35 ngày','Bán lẻ yếu','Gia hạn 80%','Kết hợp','Chỉ dùng 25% tiền mở kỳ','Chậm thu ở tuần 5','Tái cấp vốn đến muộn','DSO tăng 3,1 ngày']
body=section(8,'Khi giảm nợ lại làm tăng áp lực trả tiền',f'''
<p class="lead">Nếu chỉ được gia hạn 80% nợ cũ, doanh nghiệp phải trả nhiều gốc hơn. Nợ cuối kỳ giảm khiến điểm tài chính trông tốt hơn, trong khi DSCR chỉ đạt 0,703×. Quy tắc kiểm tra dòng tiền chuyển hồ sơ sang rà soát sâu.</p>
<div id="gradeHistory" class="overflow"></div>
<p>Đòn bẩy là nợ vay / EBITDA. Bao phủ là EBIT / lãi tiền mặt. Chuyển đổi là CFO / lãi sau thuế. Năm 2023 tỷ lệ chuyển đổi cao vì lợi nhuận sát 0. Hai năm kế tiếp cùng 2 điểm nhưng nguyên nhân đã đổi từ bao phủ lãi sang chuyển đổi tiền.</p>
<div class="interactive finance">{menu('gradeChoice','Thử điểm năm 2026F',cases[:5]+cases[-1:],3)}<div id="gradeResult" aria-live="polite"></div></div>
<details><summary>Quy tắc tính điểm và chuyển nhóm</summary><p>Mỗi lần vượt ngưỡng bất lợi cộng một điểm. Nợ/EBITDA trên 3 và 4 lần, bao phủ dưới 4 và 2 lần, chuyển đổi dưới 1 và 0,8 lần, biên FCF dưới 2% và 0%. Lỗ nhận 2 điểm chuyển đổi. Tổng 0–1 theo dõi thường, 2–3 tăng giám sát, 4–8 rà soát sâu.</p><p>Lỗ, bao phủ dưới 1× hoặc dự phóng vi phạm DSCR hay sàn tiền buộc rà soát sâu. Điểm chỉ hỗ trợ theo dõi. Thiếu nhãn vỡ nợ để hiệu chỉnh PD. Điểm dự phóng không thay thế cảnh báo từ dữ liệu cập nhật.</p></details>
<a class="src" href="grades.csv">Điểm từng thành phần ↓</a>''')
body+=section(9,'Giảm 10 tỷ có làm khoản vay an toàn hơn?',f'''
<p class="lead">Ở mô hình mở rộng, giảm hạn mức từ 500 xuống 490 tỷ giúp 32 trong 20.000 đường mô phỏng tránh vi phạm DSCR. Ngay cả khi không cấp mới, 22,45% số đường vẫn dưới 1,20×.</p>
<div class="interactive finance">{menu('shockChoice','Cấu trúc cú sốc',['Đối chứng phiên bản 1','Tách yếu tố chung','Mở rộng có tương quan','Yếu tố chung giảm 1 độ lệch chuẩn'],2)}
<div id="stressBars"></div><div id="stressReading" aria-live="polite"></div></div>
<div class="overflow" id="riskGrid"></div>
<p>Đuôi 5% là bình quân thiếu hụt so với sàn 2.000 tỷ trong 1.000 đường có mức thiếu lớn nhất, kể cả số 0. Mỗi đường kiểm tra 52 tuần. Cột cuối năm chỉ kiểm tra tuần 52.</p>
<aside>Thêm biến thời gian thu tiền và dời một phần tiền tuần 5 sang tuần 6. Các mức vay chịu cùng cú sốc trong từng cấu hình. Tần suất vi phạm phản ánh giả định mô phỏng, không phải xác suất vỡ nợ của MWG.</aside>
<a class="src" href="stress.csv">16 kết quả và sai số mô phỏng ↓</a>''')
body+=section(10,'Giá cho vay có bù được rủi ro?',f'''
<p class="lead">Nếu chưa xác minh quyền xử lý hàng, mô hình chưa ghi nhận thu hồi. Ở PD giả định 1,2%, khoản 500 tỷ rút đủ cần lãi suất 9,90% để đạt mục tiêu lợi nhuận trên vốn. Báo giá 9,50% thiếu 40 điểm cơ bản.</p>
<div class="interactive finance"><div class="riskInputs">
{menu('limitChoice','Hạn mức (tỷ)',['490','500'],1)}
{menu('useChoice','Tỷ lệ rút',['60%','80%','100%'],2)}
{menu('ccfChoice','CCF phần chưa rút',['0%','50%','100%'],1)}
{menu('pdChoice','PD giả định một năm',['0,6%','1,2%','2,4%'],1)}
{menu('poolChoice','Tình trạng bảo đảm',['Chưa xác minh','Đã xác minh · cơ sở','Hàng chậm bán','Thanh lý bất lợi'])}</div>
<div id="quote" aria-live="polite"></div></div>
<div id="costBridge" class="overflow"></div>
<p>EAD bằng dư đã rút cộng phần chưa rút nhân CCF. LGD dựa trên thu hồi sau chiết khấu, có sàn giả định 10%. Tổn thất kỳ vọng một năm bằng PD × LGD × EAD. Giá sàn tính trên dư đã rút, bao gồm phí thu trên phần chưa rút.</p>
<aside>Quyền xử lý hàng, mức ứng trước và giá trị thu hồi là ba vấn đề riêng. Ngay cả khi giá đủ bù rủi ro, cơ sở vay tối đa chỉ 490,80 tỷ. Bảng này không mở quyền giải ngân.</aside>
<a class="src" href="pricing.csv">216 phương án định giá ↓</a>''')
body+=section(11,'Cảnh báo nào cần xử lý trước?',f'''
<p class="lead">Trong 12 tháng đến 09/2026, CFO chỉ bằng 0,22 lần lợi nhuận. Tồn kho cuối kỳ tăng 28,56% so với tháng 12 dù nợ giảm. Cần xác minh tuổi hàng và tiền thu sau ngày chốt trước khi kết luận hàng mất giá.</p>
<div class="overflow"><table><thead><tr><th>Quan sát</th><th>FY2025</th><th>09/2026</th></tr></thead><tbody>
<tr><td>CFO / doanh thu</td><td>3,91%</td><td>1,28%</td></tr>
<tr><td>CFO / lợi nhuận</td><td>0,87×</td><td>0,22×</td></tr>
<tr><td>Tồn kho cuối kỳ · tỷ</td><td>27.267</td><td>35.054</td></tr>
<tr><td>Nợ vay cuối kỳ · tỷ</td><td>29.931</td><td>27.774</td></tr></tbody></table></div>
<p>Kỳ cập nhật chồng lấn quý IV/2025. Ba chỉ báo quan sát giữ nguyên khi đổi kịch bản. Các ngưỡng DSCR, tiền, tái cấp và hồ sơ dưới đây thuộc tình huống giả định.</p>
<div class="interactive finance">{menu('alertChoice','Thử điều kiện giám sát',cases)}<div id="alertSummary" aria-live="polite"></div></div>
<div id="alertRows"></div>
<p>Hạn xử lý tính theo ngày làm việc sau khi phát hiện. Tín dụng đối chiếu tiền hàng tuần, kiểm tra tài sản hàng tháng và tính lại DSCR hàng quý. Thiếu dữ liệu phải bổ sung trước khi kết luận. Cảnh báo không xác nhận vi phạm hợp đồng thực tế.</p>
<a class="src" href="watch.csv">63 lần kiểm tra và đầu mối ↓</a>''')
p=ROOT/'index.html'
s=p.read_text()
s=s[:s.index('<section id="m8">')]+body+s[s.index('<section id="m12">'):]
s=s.replace('V2.0 · PHASE 2','V2.0 · PHASE 3').replace('?v=phase2','?v=phase3')
s=s.replace('08　Xếp hạng','08　Điểm rủi ro').replace('09　Kiểm tra rủi ro','09　Monte Carlo')
if 'risk-data.js' not in s:
    s=s.replace('</html>','<script src="risk-data.js?v=phase3"></script><script src="risk-ui.js?v=phase3"></script></html>')
    s=s.replace('<a href="#m5">','<a href="#m10">Thử giá và RAROC</a><a href="#m5">')
p.write_text(s)
