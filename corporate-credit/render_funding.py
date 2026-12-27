"""Embed V3 outputs for offline use. Keep V2 isolated in collapsed comparisons."""
import csv
import json
import re
from finance import ROOT

labels = ['Cơ sở','Vòng vay 9 tuần','Vòng vay 7 tuần','Bán ở tuần 17','Giảm giá 18%','DSO tăng 3,1 ngày','Trả sớm 3,35 ngày',
          'Tồn thêm 5 ngày và loại 30%','Loại 30% tài sản','Chỉ dùng 25% tiền','DSO tăng 0,65 ngày',
          'Trễ tái cấp 2 tuần','Trễ + tiền gửi tuần 1','Trễ + tiền gửi tuần 13',
          'Tập trung nợ + hai nguồn','Tái cấp 95%, lãi 7%','Suy giảm kết hợp']


def read(name):
    with (ROOT/('v3-'+name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def pack(row, keys):
    return [round(float(row[k]),6) for k in keys.split()]


drivers = read('drivers')
options = ''.join(f'<option value="{r["case"]}">{name}</option>' for r,name in zip(drivers,labels,strict=True))
cases = {}
for r in read('capacity'):
    cases[r['case']+r['line']] = dict(summary=r,annual=[],weeks=[])
for r in read('annual'):
    cases[r['case']+r['line']]['annual'].append(pack(r,'tech food other lot_sale sales gross_profit opex da ebit interest tax profit wc cfo capex release cfi cff cash sti debt assets liabilities equity cfads gross_service refi service dscr gross_dscr room ar stock purchases ap dpo'))
for r in read('weeks'):
    cases[r['case']+r['line']]['weeks'].append(pack(r,'opening operating bank_due upas renewed interest_old sti_cash lot_inventory lot_ar lot_receipt lot_service closing draw'))
(ROOT/'funding-data.js').write_text('const fundingCases='+json.dumps(cases,separators=(',',':'))+';\n')
source='https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/V3-PHASE2.md'
parts = [
f'''<h2>Doanh thu tăng có đủ trả nợ?</h2>
<p class="lead">Ở phương án cơ sở, đề nghị 500 tỷ vượt trần tài sản 9,2 tỷ dù dòng tiền đủ trả nợ sau tái cấp. Chọn một phương án để xem cùng giả định xuyên suốt Module 04–07.</p>
<div class="interactive finance" id="funding"><label>Kịch bản <select id="fundCase">{options}</select></label>
<label>Khoản vay giả định <select id="fundLine"><option value="500">500 tỷ</option><option value="490">490 tỷ</option><option value="0">Không vay mới</option></select></label>
<strong id="fundSummary" aria-live="polite"></strong><p><a href="#m5">13 tuần</a> · <a href="#m6">Vốn lưu động</a> · <a href="#m7">Sức vay</a></p></div>
<p>Phân tích hồi cứu từ BCTC hợp nhất cuối 2025. Kịch bản cơ sở cho điện tử tăng 6%, thực phẩm 13%, mảng khác 4%. Lô hàng giả định nằm ngoài doanh thu thường xuyên. Chi phí hoạt động gồm phần cố định và phần biến đổi theo doanh thu.</p>
<div id="fundAnnual" class="overflow"></div>
<p class="ref">Tỷ đồng · Chi phí trình bày theo độ lớn. Số dư tiền âm biểu thị nhu cầu vốn chưa giải quyết. Chưa đưa thu nhập tài chính hay cổ tức vào dự phóng. Các bảng dự báo không thay thế báo cáo riêng của bên vay.</p>
<a class="src" href="v3-annual.csv">108 bộ báo cáo + 27 bộ bổ sung ↓</a><a class="src" href="v3-drivers.csv">Giả định ↓</a><a class="src" href="{source}">Phương pháp ↗</a>'''.replace('108 bộ báo cáo + 27 bộ bổ sung','153 bộ báo cáo'),
'''<h2>Tiền về có kịp ngày trả nợ?</h2>
<p>Trong 33.874,27 tỷ đầu tư ngắn hạn, tiền gửi chiếm 20.957,06 tỷ. Phần còn lại gồm trái phiếu và các khoản khác. Cơ sở chưa tính nguồn này vào tiền khả dụng. Hai kịch bản tiền gửi cùng giải phóng 35% sau dự phòng 2% trên phần chọn, nhưng khác tuần tiền về.</p>
<div class="interactive"><a href="#funding" id="weekChoice"></a><label>Tuần bắt đầu <output id="fundWindow"></output><input id="fundWeek" type="range" min="1" max="40" value="1"></label><strong id="fundLow" aria-live="polite"></strong></div>
<div class="overflow" id="fundWeeks"></div>
<p class="ref">HĐ là dòng hoạt động sau thuế và CapEx, trước lãi và lô hàng. Gốc cũ gồm ngân hàng và UPAS. Cột lô hàng bằng thu tiền trừ dịch vụ nợ mới. Rút vốn và mua hàng cùng tuần bù nhau. Đáy theo đầu và cuối tuần chưa đo thiếu hụt trong ngày.</p>
<aside>Trễ tái cấp 2 tuần làm thiếu tối đa 2.129,18 tỷ ở đề nghị 500 tỷ. Nếu tiền gửi về tuần 1, khoản thiếu được bù. Chờ đến tuần 13 vẫn thiếu 1.094,75 tỷ ngay tuần 1.</aside>
<a href="v3-weeks.csv" class="src">Lịch 52 tuần ↓</a><a class="src" href="entity-template.csv">Mẫu riêng pháp nhân ↓</a><a class="src" href="https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/entity.py">Đối chiếu thực tế ↗</a>''',
'''<h2>Lô hàng có tự trả được nợ?</h2>
<p>Khoản vay mua hàng tuần 1, thu sau bán một tuần và trả cả gốc lẫn lãi ở tuần 13. Theo dõi riêng tiền thu của lô để nhận diện tình huống phải dùng nguồn khác dù DSCR năm vẫn đạt.</p>
<a href="#funding" id="lotChoice"></a><div class="overflow" id="fundLot"></div><div id="lotNote" class="signal"></div>
<h3>Vốn lưu động thường xuyên</h3><div class="overflow" id="fundWC"></div>
<p>DSO gốc chỉ khoảng 0,59 ngày vì dùng phải thu khách hàng. Thêm 3,1 ngày tương đương giữ lại khoảng 1.431 tỷ ở doanh thu cơ sở. Đây là cú sốc lớn cho nhà bán lẻ. DPO tính trên hàng mua ước tính, nên tồn kho tăng cũng có thể kéo theo phải trả tăng.</p>
<p>Tại 500 tỷ, đệm DSCR cơ sở cạn nếu riêng DSO tăng 0,87 ngày, DIO tăng 1,21 ngày hoặc kỳ thanh toán rút ngắn 1,07 ngày (xấp xỉ). Lọc 30% hàng chậm luân chuyển khỏi rổ bảo đảm riêng làm trần làm tròn giảm từ 490 còn 340 tỷ.</p>
<a class="src" href="v3-reverse.csv">64 tổ hợp vốn lưu động ↓</a>''',
'''<h2>Bao nhiêu nợ phải được tái cấp?</h2>
<p class="lead">Thuyết minh 24 ghi nhận 29.107,66 tỷ vay ngân hàng đáo hạn từ 07/01 đến 25/09/2026 và 823,28 tỷ UPAS riêng. Mô phỏng chia khoản ngân hàng thành 7 nhóm và giả định mỗi lần vay lại kéo dài 13 tuần. UPAS trả tuần 10.</p>
<a href="#funding" id="capChoice"></a><div class="overflow" id="fundCap"></div>
<div id="fundVerdict" class="signal" aria-live="polite"></div>
<p>Mức 1,20× dùng đo điểm hòa vốn. Trần kỹ thuật yêu cầu thêm đệm đến 1,25×, tiền ít nhất 2.200 tỷ, lô hàng tự trả đúng hạn và giới hạn tài sản. Thử 0–500 tỷ theo bước 10. Chưa có chứng từ pháp nhân, lịch nợ và quyền ưu tiên nên chưa được rút.</p>
<aside>Đối chiếu V2 tại 500 tỷ. Với một lần tái cấp cuối năm, ngưỡng đúng theo bước 0,01 điểm là 91,12%. V3 cần 98,12% mỗi lần đến hạn trong kịch bản cơ sở. Hai tỷ lệ có tần suất khác nhau. Module 08–12 và hồ sơ hội đồng vẫn dùng V2.</aside>
<h3>Thử lại với báo cáo 9 tháng 2026</h3><p>Không thêm khoản vay giả định, mô hình 13 tuần cho dư nợ tuần 39 cao hơn số công bố 408 tỷ, nhưng đánh giá thấp số tiền vay mới tới 34.531 tỷ. Thử vòng vay 7 tuần thu hẹp sai lệch vay mới còn 7.305 tỷ. Khi áp dụng nhịp này cho đề nghị 500 tỷ, DSCR còn 1,099× và trần kỹ thuật về 0. Đây là phép thử sau khi có số thực tế. Chưa xác minh kỳ hạn từng hợp đồng.</p><a class="src" href="v3-9m.csv">Đối chiếu 9 tháng ↓</a><a class="src" href="v3-capacity.csv">Tổng hợp ↓</a><a class="src" href="v3-sizing.csv">867 mức kiểm tra ↓</a>''']
page=ROOT/'index.html'
html=page.read_text()
for n,body in enumerate(parts,4):
    start=f'<section id="m{n}">'
    before,rest=html.split(start,1)
    old,after=rest.split('</section>',1)
    legacy=old.split('<summary>Đối chiếu V2 · giả định độc lập</summary>')[-1].removesuffix('</details>')
    html=before+start+f'<small>MODULE 0{n}　/　12 · V3.0 PHASE 2</small>'+body+'<details><summary>Đối chiếu V2 · giả định độc lập</summary>'+legacy+'</details></section>'+after
html=html.replace('V3.0 · PHASE 1','V3.0 · PHASE 2').replace('01–03 đã lên V3.0 · Module 04–12','01–07 đã lên V3.0 · Module 08–12')
html=html.replace('Nếu 95% nợ ngắn hạn được gia hạn, vì sao vẫn nên hoãn khoản vay 500 tỷ đồng?', 'Vì sao DSCR đạt 1,298× mà vẫn nên hoãn khoản vay 500 tỷ đồng?')
html=html.replace('ui.js?v=phase3"></script><script src="risk-data','ui.js?v=302"></script><script src="risk-data')
html=html.replace('href="Credit-Research-V2.pdf"', 'href="Credit-Research-V2.pdf?v=302"')
if 'funding-data.js' not in html:
    html=html.replace('<a href="#forecast">','<a href="#funding">Thử sức vay V3.0</a><a href="#forecast">',1)
    html=html.replace('</html>','<script src="funding-data.js?v=302"></script><script src="funding.js?v=302"></script></html>')
page.write_text(html)
