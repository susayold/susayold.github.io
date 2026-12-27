from committee3 import ROOT,PROOF
p=ROOT/'index.html'
s=p.read_text()
s=s.replace('V3.0 · PHASE 3','V3.0 · PHASE 4').replace('Module 01–11 đã lên V3.0 · Module 12 và hồ sơ hội đồng giữ bản V2.0','Module 01–12 · Hồ sơ V3.0 · Khoản vay 13 tuần')
s=s.replace('Module 12 và hồ sơ hội đồng vẫn dùng V2.','Xem kết luận V3 ở Module 12.').replace('Module 12 và tờ trình là bản V2 độc lập. Kết quả V3 chưa chuyển vào hội đồng.','Module 12 dùng chung kịch bản. Xác nhận hồ sơ chỉ có hiệu lực trong mô phỏng.')
pdf='<a href="Credit-Approval-Memo-V3.pdf">Credit Approval Memo V3 ↓</a><a href="Credit-Research-V3.pdf">Báo cáo V3.0 ↓</a>'
s=s.replace('<a href="Credit-Approval-Memo.pdf">Credit Approval Memo V2 ↓</a><a href="Credit-Research-V2.pdf?v=302">Báo cáo V2.0 ↓</a>',pdf)
menus=''
for key,label in zip(['case3','size3','pool3','terms3'],['Kịch bản hội đồng','Đề nghị','Rổ tài sản','Điều kiện giá']):
    menus+=f'<label>{label}<select id="cc{key}">'+s.split(f'id="{key}">')[1].split('</select>')[0]+'</select></label>'
proof=''.join(f'<label style="display:block;margin:9px 0"><input type="checkbox" autocomplete="off" id="cp{code}" style="width:18px;height:18px"> <b>{owner}</b> · {desc}</label>' for code,owner,desc in PROOF)
a,t=s.split('<section id="m12">')
b,t=t.split('<h3>Cơ sở phương pháp')
marker='<details><summary>Đối chiếu V2 · khoản vay 12 tháng</summary>'
if marker in b: b=b.split(marker)[1].rsplit('</details>',1)[0]
url='https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/V3-PHASE4.md'
s=a+f'''<section id="m12"><small>MODULE 12　/　12 · V3.0 PHASE 4</small>
<h2>Hội đồng có nên cấp 500 tỷ?</h2>
<p class="lead">Hoãn. Khoản vay hàng tồn kho kỳ hạn 13 tuần vượt trần giả định 9,2 tỷ. Giảm còn 490 tỷ chỉ để lại 0,8 tỷ đệm tài sản. Nếu nợ hiện hữu quay vòng 7 tuần, trần cấp thêm về 0.</p>
<div class="buttons">{pdf}</div>
<p>Hồ sơ MWG-V3-01 · 27/12/2026 · Hai PDF ghi nhận đề nghị gốc. Thử phương án khác bên dưới để xem điều gì cần thay đổi trước khi trình lại.</p>
<div class="interactive finance">{menus}</div>
<div class="signal" role="status" id="ccresult"></div>
<div class="overflow" id="ccmatrix"></div>
<p class="note">DSCR và tiền theo dòng tiền tại 9,50%/năm, rút đủ. Mô phỏng đo tỷ lệ dưới 1,20×, không đo vỡ nợ. Các phương án rút 60% chỉ thay đổi kinh tế khoản cấp ở Module 10.</p>
<h3>Bằng chứng nào sẽ thay đổi kết luận?</h3>
<p>Đánh dấu để giả lập hồ sơ đã kiểm tra. Đổi lựa chọn sẽ xóa xác nhận. Thiếu một trong hai xác nhận Legal và Collateral thì giá trị ghi nhận bằng 0 dù đã chọn rổ tốt. Hạng và cảnh báo hồ sơ ở Module 08–11 vẫn phản ánh dữ liệu gốc.</p>
<div id="ccproof">{proof}</div>
<aside id="ccaction" aria-live="polite"></aside>
<h3>Phản biện độc lập</h3>
<p>Ở 490 tỷ, tỷ lệ dưới ngưỡng tăng từ 40,14% lên 68,98% nếu kỳ tái cấp rút còn 7 tuần. Khi lô hàng bán muộn, DSCR năm vẫn đạt 1,301× nhưng thiếu 501,64 tỷ đúng ngày trả. Yêu cầu đối chiếu lịch đáo hạn và dòng thu riêng trước mọi lần trình lại.</p>
<a href="v3-record.csv">Phiếu hoãn ↓</a> · <a href="v3-committee.csv">561 tổ hợp ↓</a> · <a href="{url}">Quy tắc và nguồn ↗</a>
'''+marker+b+'</details><h3>Cơ sở phương pháp'+t
if 'src="committee3.js' not in s:
    s=s.replace('</html>','<script src="committee3-data.js?v=304"></script><script src="committee3.js?v=304"></script></html>')
p.write_text(s)
