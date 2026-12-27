"""Build offline evidence tables from the same outputs used by tests."""
import csv
import json
from finance import ROOT
from credit3 import RULES


def rows(name):
    with (ROOT/('v3-'+name+'.csv')).open() as stream:
        yield from csv.DictReader(stream)


def numbers(r,keys):
    return [float(r[k]) for k in keys.split()]


grades={r['case']:r for r in rows('grades')}
stress={}
prices={}
watch={}
for r in rows('stress'):
    stress.setdefault(r['case']+r['line'],{})[r['mode']]=numbers(r,'median p05 below cash hidden lot any_hit tail se paired paired_se')
for r in rows('prices'):
    prices[r['case']+r['line']+r['pool']+r['terms']]=numbers(r,'pd_year pd_term ead base recovery lgd el capital net raroc floor offered dscr low lot_gap ftp opex fees')
for r in rows('watch'):
    key=r['case']+r['line']+r['pool']+r['terms']
    watch.setdefault(key,[]).append([float(r['value']) if r['value'] else None,r['status']])
assert len(watch)==561 and all(len(x)==9 for x in watch.values())
data=dict(grades=grades,stress=stress,prices=prices,watch=watch,rules=list(RULES.values()))
(ROOT/'credit3-data.js').write_text('const creditStudy='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')

page=ROOT/'index.html'
s=page.read_text()
menu=s.split('id="fundCase">')[1].split('</select>')[0]
sections=[
f'''<h2>Doanh nghiệp có đủ sức trả nợ hiện hữu?</h2>
<p class="lead">Xếp hạng trên dòng tiền trước khi cấp khoản mới. Chất lượng tài sản bảo đảm chỉ tác động đến mức thu hồi và giới hạn khoản vay.</p>
<div id="risk3" class="interactive finance"><label>Kịch bản liên kết 04–11 <select id="case3">{menu}</select></label>
<label>Khoản vay <select id="size3"><option value="500">500 tỷ</option><option value="490">490 tỷ</option><option value="0">Không vay mới</option></select></label>
<strong id="band3" aria-live="polite"></strong><p><a href="#funding">Kiểm tra dòng tiền</a> · <a href="#m9">Stress</a> · <a href="#m10">Định giá</a> · <a href="#m11">Cảnh báo</a></p></div>
<div class="overflow" id="drivers3"></div>
<p>Điện tử chiếm 68,42% doanh thu ngoài tập đoàn năm 2025. Chưa đủ hồ sơ về quản trị và chuyển tiền nội bộ nên hạng tốt nhất tạm thời là B. Hạng C khi nợ hiện hữu ăn vào đệm. Hạng D khi vi phạm ngưỡng dừng trong mô hình, chưa đồng nghĩa vỡ nợ.</p>
<aside>PD năm A/B/C/D lần lượt 0,6% / 1,2% / 2,4% / 4,8%. Đây là thang giả định để thử giá. Không có dữ liệu vỡ nợ để ước lượng PD thực của MWG.</aside>
<a class="src" href="v3-grades.csv">Hạng theo kịch bản ↓</a><a class="src" href="v3-evidence.csv">153 tổ hợp bằng chứng ↓</a>''',
'''<h2>Chậm tái cấp ảnh hưởng đến tuần nào?</h2>
<a id="pick9" href="#risk3"></a><p>20.000 đường mô phỏng mỗi cấu hình, theo lịch nợ 52 tuần. So sánh cùng cú sốc ở 0, 490 và 500 tỷ. Dùng lãi suất ban đầu 9,5%.</p>
<div class="overflow" id="matrix3"></div><div class="signal" id="tail3"></div>
<p class="ref">P5 là phân vị 5% của DSCR ròng. Thiếu tiền khi đáy dưới 2.000 tỷ. Cột bất kỳ tính mỗi đường một lần nếu vi phạm DSCR, sàn tiền hoặc thiếu thu từ lô hàng. Tắt trễ bổ sung vẫn giữ số tuần trễ cố định trong kịch bản đã chọn.</p>
<aside>Tần suất vi phạm trong mô phỏng phụ thuộc phân phối giả định. Không dùng làm PD hay tỷ lệ nợ xấu. Sai số Monte Carlo chỉ đo nhiễu do lấy mẫu.</aside>
<a class="src" href="v3-stress.csv">204 cấu hình và sai số ↓</a>'''.replace('ảnh hưởng đến tuần nào?', 'làm tăng rủi ro thiếu tiền bao nhiêu?'),
'''<h2>Giá đủ bù rủi ro, tài sản có đủ?</h2>
<a id="pick10" href="#risk3"></a><div class="interactive finance">
<label>Tài sản <select id="pool3"><option value="unverified">Chưa xác minh</option><option value="verified">Giả định đã xác minh</option><option value="aged">Hàng chậm bán</option><option value="severe">Thanh lý bất lợi</option></select></label>
<label>Giả định định giá <select id="terms3"><option value="standard">Rút đủ · vốn 10%</option><option value="stress">PD gấp đôi · vốn 15%</option><option value="partial">Rút 60% · CCF 50%</option><option value="full_ccf">Rút 60% · CCF 100%</option></select></label>
<strong id="price3" aria-live="polite"></strong></div><div class="overflow" id="bridge3"></div>
<p id="retest3"></p>
<p>Thời hạn 13 tuần. Giá thử lại lấy mức cao hơn giữa 9,5% và giá sàn làm tròn lên một điểm cơ bản. Kiểm tra lại trên toàn hạn mức. Kịch bản sử dụng 60% chỉ thay đổi thu nhập và rủi ro phía ngân hàng. Xác minh tài sản giả định không mở quyền giải ngân.</p>
<a class="src" href="v3-prices.csv">544 phương án định giá ↓</a>''',
'''<h2>Cảnh báo nào cần dừng, ai xử lý?</h2>
<a id="pick11" href="#risk3"></a><p>Các chỉ báo dự phóng dưới đây dùng lãi suất 9,5% và lựa chọn tài sản, chi phí tại <a href="#m10">Module 10</a>. Cảnh báo mở cần người xử lý, bằng chứng khắc phục và người kiểm tra độc lập trước khi đóng.</p>
<div id="status3" class="signal" aria-live="polite"></div><div id="events3"></div>
<h3>Kiểm tra cảnh báo sớm trên 34 mã</h3>
<p>Dùng CFO/doanh thu năm gốc để cảnh báo CFO âm năm sau. Trên 102 cặp, ngưỡng 2% phát hiện một nửa số trường hợp. Trong 30 cảnh báo, 22 trường hợp vẫn có CFO không âm.</p>
<div class="overflow"><table><thead><tr><th>Ngưỡng dưới</th><th>Đúng</th><th>Báo sai</th><th>Bỏ sót</th><th>Độ bao phủ</th></tr></thead><tbody>
<tr><td>0%</td><td>6</td><td>12</td><td>10</td><td>37,5%</td></tr>
<tr><td>2%</td><td>8</td><td>22</td><td>8</td><td>50,0%</td></tr>
<tr><td>4%</td><td>12</td><td>23</td><td>4</td><td>75,0%</td></tr></tbody></table></div>
<p>Ngưỡng 4% đáng thử trên mẫu mới. Ba ngưỡng cùng được xem trên một mẫu ngắn, đa ngành, chưa tái tạo đầy đủ ngày công bố. Chỉ dùng tín hiệu này để rà soát dòng tiền.</p>
<aside>Module 12 và tờ trình là bản V2 độc lập. Kết quả V3 chưa chuyển vào hội đồng.</aside>
<a class="src" href="v3-watch.csv">Sổ cảnh báo ↓</a><a class="src" href="v3-alert-validation.csv">Kiểm định từng năm ↓</a>''']
split='<summary>Đối chiếu V2 · mô hình riêng</summary>'
for n,body in enumerate(sections,8):
    tag=f'<section id="m{n}">'
    before,rest=s.split(tag,1)
    old,after=rest.split('</section>',1)
    legacy=old.split(split)[-1].removesuffix('</details>')
    s=before+tag+f'<small>MODULE {n:02}　/　12 · V3.0 PHASE 3</small>'+body+'<a class="src" href="https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/V3-PHASE3.md">Phương pháp ↗</a><details>'+split+legacy+'</details></section>'+after
s=s.replace('V3.0 · PHASE 2','V3.0 · PHASE 3').replace('01–07 đã lên V3.0 · Module 08–12','01–11 đã lên V3.0 · Module 12').replace('Module 08–12 và hồ sơ hội đồng vẫn dùng V2','Module 12 và hồ sơ hội đồng vẫn dùng V2')
if 'credit3-data.js' not in s:
    s=s.replace('<a href="#funding">Thử sức vay','<a href="#risk3">Thử rủi ro và giá</a><a href="#funding">Thử sức vay',1)
    s=s.replace('</html>','<script src="credit3-data.js?v=303"></script><script src="credit3.js?v=303"></script></html>')
page.write_text(s)
