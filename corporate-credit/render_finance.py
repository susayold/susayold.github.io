"""Build offline scenario tables and the weekly explorer from the same projections."""
from finance import ROOT, CASES, statements, weekly, limits, assess
import json

names=['Cơ sở','Trả sớm 3,35 ngày','Bán lẻ yếu','Gia hạn 80%','Kết hợp',
       'Chỉ dùng 25% tiền đầu kỳ','Chậm thu 80% ở tuần 5','Tái cấp vốn đến muộn','DSO tăng 3,1 ngày']
series={}
for (key,c),label in zip(CASES.items(),names):
    x=statements(c)
    path=weekly(c,x[0])
    series[key]=dict(label=label,annual=[[round(r[k],5) for k in
        'sales ebit interest tax profit dwc cfo cfi cff cash assets liabilities equity gap maturity refinance principal debt cfads service dscr'.split()] for r in x],
        weekly=[[round(r[k],5) for k in 'opening collections suppliers opex tax capex interest draw purchase gross_due refinance closing'.split()] for r in path],
        **limits(c),**assess(c))

src='https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/'
def section(n,title,content):
    return f'<section id="m{n}"><small>MODULE 0{n}　/　12 · PHASE 2</small><h2>{title}</h2>{content}<a class="src" href="{src}PHASE2.md">Phương pháp và giả định ↗</a></section>'

def menu(name,items):
    return '<select id="'+name+'">'+''.join(f'<option value="{k}">{series[k]["label"]}</option>' for k in items)+'</select>'

body=section(4,'Tiền trả nợ đi qua ba báo cáo như thế nào?',f'''
<p class="lead">Ở cơ sở, lợi nhuận dự phóng năm đầu là 4.877 tỷ. Tiền kinh doanh đạt 5.116 tỷ sau khi mua lô hàng riêng. Tiền sẵn trả nợ đạt 5.644 tỷ. Vì sao ba số này khác nhau?</p>
<p>Hồ sơ hợp nhất giả định rút 500 tỷ và mua hàng cùng lúc. CFO trừ tiền mua, dòng tài trợ ghi nhận tiền rút. Để tính CFADS trước tài trợ, cộng lại tiền mua riêng và lãi đã trừ trong CFO, sau đó trừ CapEx. Gốc mới vẫn phải trả đủ cuối năm.</p>
<div class="interactive finance"><label>Kịch bản ba năm{menu("plan",[k for k in series if k not in ("Late","Restricted","Collections")])}</label><div id="bridge" aria-live="polite"></div></div>
<div id="annualTable" class="overflow"></div>
<p>Đơn vị tỷ đồng, trừ DSCR. Kịch bản lấy FY2025 làm gốc. Cơ sở tăng doanh thu 8% rồi 5% mỗi năm, giữ biên EBIT, khấu hao 1.891 tỷ và CapEx 0,9% doanh thu. Thuế giả định 20% phần lãi trước thuế dương. Giữ nguyên lô hàng riêng, không giả định bán để trả nợ.</p>
<aside>Chênh lệch tài sản trừ nợ và vốn chủ 0,001 tỷ có từ số mở kỳ. Không thêm tiền để ép cân đối. Nếu tiền âm, số năm sau chỉ là phép kéo dài khi chưa có nguồn bù.</aside>
<a class="src" href="projections.csv">18 bộ báo cáo và lịch nợ ↓</a>''')
body+=section(5,'13 tuần nào tạo áp lực thanh khoản?',f'''
<p class="lead">DSCR cả năm không cho biết có trả được đúng ngày. Chọn một kịch bản cho khoản 500 tỷ và di chuyển cửa sổ 13 tuần để kiểm tra dòng thu, chi và nhu cầu bù tiền.</p>
<div class="interactive finance"><label>Kịch bản thanh khoản{menu("timing",series)}</label>
<label>Tuần bắt đầu <output id="windowText"></output><input id="startWeek" type="range" min="1" max="40" value="1"></label>
<div id="lowPoint" aria-live="polite"></div>
<div id="weekChart"></div></div>
<div class="overflow" id="weekTable"></div>
<p>Thu gồm thu khách hàng. Chi gồm trả nhà cung cấp, vận hành, thuế và CapEx. Nợ ròng gồm lãi và gốc đến hạn trừ tái cấp vốn. Rút vốn và mua lô hàng tuần 1 bù nhau. Sàn 2.000 tỷ áp dụng cả lúc mở kỳ. Lịch 4–4–5 tuần mỗi quý là giả định phân bổ, chưa đo đáy trong ngày.</p>
<aside>Giới hạn tiếp cận 25% chỉ thay tiền mở kỳ, giữ dòng hoạt động hợp nhất. Thiếu 750,02 tỷ ngay lúc mở kỳ. Muốn kết luận về pháp nhân vay cần điền lịch riêng, xác nhận tiền tự do và cam kết giải ngân.</aside>
<a class="src" href="weekly.csv">468 dòng theo tuần ↓</a><a class="src" href="entity-template.csv">Mẫu pháp nhân 13 tuần ↓</a><a class="src" href="{src}entity.py">Đối chiếu thực tế ↗</a>''')
body+=section(6,'Một ngày thu chậm đáng giá bao nhiêu?', '''
<p class="lead">Năm đầu, mỗi ngày thu tiền chậm hút 461,38 tỷ. Mỗi ngày tăng tồn kho hoặc trả nhà cung cấp sớm hút 369,64 tỷ. DSO dùng doanh thu, DIO và DPO dùng giá vốn.</p>
<p>Chu kỳ tiền dựa trên số dư bình quân giảm từ 46,80 xuống 40,34 ngày trong 2025. Trong đó 3,35 ngày đến từ kéo dài thanh toán. Dự báo dùng số dư cuối kỳ để đo tiền bị giữ lại, theo quy ước 365 ngày.</p>
<div class="overflow"><table><thead><tr><th>Cú sốc riêng</th><th>Đệm DSCR còn lại · tỷ</th></tr></thead><tbody>
<tr><td>Cơ sở</td><td>1.395,56</td></tr><tr><td>Trả sớm 3,35 ngày</td><td>157,25</td></tr><tr><td>Thu chậm 3,1 ngày</td><td>−34,70</td></tr></tbody></table></div>
<aside>Khi giữ nguyên các biến khác, chỉ cần DSO tăng 3,02 ngày hoặc DIO tăng 3,78 ngày là hết đệm. Sau khi mất 3,35 ngày tín dụng nhà cung cấp, khoảng chịu đựng còn 0,43 ngày tồn kho.</aside>
<a class="src" href="#controls">Thử đồng thời ba biến ↓</a><a class="src" href="reverse.csv">3.042 tổ hợp ↓</a>''')
body+=section(7,'Giới hạn nào thực sự chặn khoản vay?', '''
<p class="lead">Với đề nghị 500 tỷ, giả định 95% nợ cũ được tái cấp đúng hạn, CFADS 5.644,28 tỷ và nghĩa vụ ròng 3.540,59 tỷ cho DSCR 1,594×. Sàn 1,20× đòi hỏi tái cấp ít nhất 91,12%.</p>
<p>Giả định toàn bộ 29.930,94 tỷ nợ cũ đến hạn cuối năm, lãi 5%. Khoản mới chịu 9,5%. Tiền tái cấp cùng ngày là 28.434,40 tỷ. Nếu đến sau hạn và chưa có nguồn bắc cầu, nhu cầu bù để giữ sàn lên tới 23.330,79 tỷ vào tuần 52.</p>
<h3>Trần theo từng kịch bản</h3><div class="overflow" id="limitTable"></div>
<p>DSCR và thiếu tiền đo tại 500 tỷ. Trần kỹ thuật kiểm tra lại từng mức vay theo bước 10 tỷ, giới hạn bởi đề nghị, tài sản 490,8 tỷ, DSCR và sàn tiền. Hồ sơ còn thiếu xác nhận nên mức được rút vẫn bằng 0.</p>
<h3>Thử giả định riêng trên nền cơ sở</h3>
<div class="interactive finance"><div id="controls"></div><div id="answer" aria-live="polite"></div><button id="reset">Đặt lại giả định</button></div>
<aside>Hồ sơ cũ ghi 1,45×. Giữ nghĩa vụ hiện tại, tỷ lệ này hàm ý CFADS 5.133,86 tỷ, thấp hơn 510,42 tỷ. Giữ CFADS hiện tại, nghĩa vụ phải cao hơn 352,01 tỷ. Đây là hai phép tính ngược độc lập. Chưa có đủ lịch gốc để quy nguyên nhân.</aside>
<a class="src" href="capacity.csv">Chín kịch bản ↓</a><a class="src" href="https://susayold.github.io/credit-risk-portfolio/corporate-underwriting/">Hồ sơ cũ ↗</a>''')
body+='<script type="application/json" id="finData">'+json.dumps(series,separators=(',',':'),ensure_ascii=False)+'</script>'
p=ROOT/'index.html'
text=p.read_text()
text=text[:text.index('<section id="m4">')]+body+text[text.index('<section id="m8">'):]
text=text.replace('V2.0 · PHASE 1','V2.0 · PHASE 2').replace('href="#evidence">Kiểm tra độ nhạy','href="#m5">Dòng tiền 13 tuần').replace('?v=phase1','?v=phase2').replace('05　Dự báo tiền','05　Dòng tiền 13 tuần')
p.write_text(text)
