from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
for f,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(f,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
c=canvas.Canvas('Harbour.pdf',pagesize=(595,842))
c.setTitle('Harbour | Phòng hộ tỷ giá và thanh khoản')
c.setAuthor('Nguyễn Phạm Khôi Nguyên')
ink='#102b42';blue='#1558bb';teal='#087663';mut='#475f72';pale='#edf4fa'
def rect(x,y,w,h,col):
 c.setFillColor(col);c.rect(x,842-y-h,w,h,stroke=0,fill=1)
def t(x,y,a,z=10,f='R',col=ink,right=False):
 c.setFillColor(col);c.setFont(f,z)
 (c.drawRightString if right else c.drawString)(x,842-y,str(a))
def page(n,tag,title):
 global y
 if n>1:c.showPage()
 rect(0,0,595,7,teal)
 t(42,43,'HARBOUR   /   QUẢN TRỊ NGÂN QUỸ',9,'B',teal);t(552,43,tag.upper(),9,'B',mut,True)
 t(42,89,title,21,'B')
 rect(42,789,510,1,pale);t(42,810,'Nguyễn Phạm Khôi Nguyên    /    Finance Research     •     26.12.2026',9,'R',mut);t(552,810,f'{n:02}    /    10',9,'B',blue,True)
 y=118
def p(s,b=False):
 global y
 f='B' if b else 'R'
 for l in simpleSplit(s,f,10.7,508):
  t(42,y,l,10.7,f,teal if b else ink);y+=16
 y+=11
def h(s):
 global y
 y+=6;t(42,y,s,13,'B');y+=24
def table(rows,widths,height=24):
 global y
 for i,row in enumerate(rows):
  rect(42,y,510,height,ink if not i else pale if i%2 else '#f9fbfd')
  x=42
  for j,(v,w) in enumerate(zip(row,widths)):
   f='R' if i else 'B'
   if fm.stringWidth(str(v),f,9)>w-10:print('wide',v,w)
   t(x+w-6 if j else x+6,y+height/2+3,v,9,f,'white' if not i else ink,j>0);x+=w
  y+=height
 y+=21
def cards(items):
 global y
 for i,(v,l) in enumerate(items):
  x=42+i*173;rect(x,y,164,65,pale);t(x+9,y+28,v,16,'B',blue);t(x+9,y+49,l,8.6,'R',mut)
 y+=91
def note(s):
 print('end',y);assert y<756
 t(42,772,s,8,'R',mut)
def v(a):return ('%.2f'%a).replace('.',',')
page(1,'Quyết định ngân quỹ   /   05','Harbour  /  Giữ tiền cho giờ chi')
p('Ưu tiên xác nhận quyền rút vốn trước giờ ghi nợ. Với hợp đồng ngoại tệ mới, thử song song phương án giảm tỷ lệ bán USD kỳ hạn. Chưa có cơ sở để thay đổi toàn bộ danh mục chỉ vì CFaR giảm nhẹ.',True)
cards([('91 ngày','Kỳ kế hoạch dòng tiền'),('6.561','Cặp tỷ lệ USD và EUR'),('58 quý','Biến động được phát lại')])
h('Ba quyết định cần tách riêng')
p('Phòng hộ tỷ giá. Chính sách bán kỳ hạn 65% USD ròng và mua kỳ hạn 75% EUR làm mức rủi ro riêng của ngoại tệ giảm từ 87,17 xuống 26,73 triệu đồng. Khi tính thêm nhiên liệu, rủi ro toàn danh mục lại tăng 32,28 triệu. Hai con số đo hai phạm vi khác nhau.')
p('Thanh khoản trong ngày. Tiền đóng cửa không xuống dưới 1.200 triệu trong kịch bản cơ sở. Tuy nhiên, nếu các khoản chi đi trước tiền thu và ngân hàng chưa giải ngân, số dư mô phỏng ngày 87 xuống âm 145,90 triệu.')
p('Nguồn vốn. Hạn mức hiện có 1.900 triệu đáp ứng được kế hoạch cơ sở. Khi giá dầu tăng, công nợ chậm thu và chỉ còn 55% hạn mức có thể sử dụng, nhu cầu hạn mức thực dùng để bảo vệ sàn lên khoảng 5.002 triệu theo chính sách hiện tại.')
table([['Đề xuất cho kỳ rà soát tới','Tiêu chí kiểm tra'],['Kiểm tra lịch rút vốn ngày 80 và 87','Tiền đến trước lệnh thanh toán'],['Thử USD 50% và EUR 73%','Theo dõi USD dư từng tuần'],['Đàm phán phụ phí nhiên liệu','Ghi rõ độ trễ và phần được bù'],['Xác nhận nguồn vốn dự phòng','Kiểm tra khả năng rút khi có cú sốc']],[258,252])
p('Harbour là doanh nghiệp giao nhận giả lập. Các ngưỡng và điều khoản trong bài phục vụ nghiên cứu. Không có hợp đồng kỳ hạn, cam kết tín dụng hay lệnh giao dịch thực tế.')
note('Quy ước • Đơn vị tiền là triệu đồng Việt Nam, trừ khi có ghi khác. D01–D91 là ngày tương đối trong mô hình.')
page(2,'Vị thế ngoại tệ','Bao nhiêu USD thực sự cần khóa giá?')
p('Harbour thu USD từ khách hàng, dùng một phần để thanh toán nhà cung cấp và mua dầu. Doanh nghiệp còn phải mua EUR cho hóa đơn riêng. Tôi ghép thu và chi theo tuần trước khi tính khối lượng kỳ hạn [1].')
table([['Dòng tiền trong 13 tuần','Khối lượng','Quy đổi triệu đồng'],['Thu USD','780.000 USD','20.248,02'],['Hóa đơn USD','364.000 USD','9.449,08'],['Dầu, 52.000 gallon','224.761,33 USD','5.834,58'],['USD ròng còn dư','191.238,67 USD','4.964,36'],['Nhu cầu EUR','39.000 EUR','1.149,15']],[205,148,157])
p('Giá quy đổi gốc là 25.959 đồng/USD, khoảng 29.465,38 đồng/EUR và 4,3223 USD/gallon. Khoảng 75,5% tiền USD thu về đã có mục đích chi bằng cùng đồng tiền. Bán kỳ hạn trên toàn bộ doanh thu sẽ bỏ qua phần bù trừ tự nhiên này.')
h('Quy mô hợp đồng ở giá cơ sở')
table([['Chính sách','USD bán kỳ hạn','EUR mua kỳ hạn'],['Hiện tại 65% / 75%','124.305,13','29.250'],['Phương án thử 50% / 73%','95.619,33','28.470'],['Chênh lệch','−28.685,80','−780']],[218,146,146])
p('Các tỷ lệ áp lên vị thế USD ròng và nghĩa vụ EUR tuần đó. Mô hình thanh toán chênh lệch kỳ hạn ngày thứ năm mỗi tuần. Điểm kỳ hạn giả định cộng 0,6% cho giao dịch bán USD và cộng 0,9% cho mua EUR so với tỷ giá gốc.')
p('Nếu tỷ giá giao ngay không đổi, khoản chênh kỳ hạn ròng là +11,60 triệu theo chính sách hiện tại, so với +7,34 triệu ở phương án thử. Mức giảm 4,26 triệu cần được xét cùng lợi ích giảm bán vượt. Giá ngân hàng, ký quỹ và phí tất toán chưa được đưa vào.',True)
note('Nguồn • Harbour.xlsx, Flows, Exposure, Markets và Policy. Các dòng quy đổi được làm tròn độc lập.')
page(3,'Phương pháp  /  Cash Flow at Risk','Đọc đúng mức rủi ro 95%')
p('Câu hỏi ở đây là dòng tiền 13 tuần sẽ giảm bao nhiêu so với kế hoạch nếu một biến động thị trường dài một quý trong quá khứ lặp lại. Đây là thước đo chênh lệch từ mốc cố định, không phải số tiền bắt buộc phải vay [2].')
h('Ba chuỗi giá và một kế hoạch cố định')
p('Từ quý I/2012 đến quý III/2026 có 59 mốc và 58 thay đổi liên tiếp. Tỷ giá VND/EUR bằng VND cho một USD chia cho EUR cho một USD. Dầu diesel vùng Vịnh Hoa Kỳ được lấy trung bình ba tháng trong quý. Các chuỗi này chỉ đại diện cho thị trường, không phản ánh giá mua dầu thực tế tại Việt Nam [3, 4].')
p('Gọi x, y và z là thay đổi tương đối của VND/USD, VND/EUR và giá dầu bằng USD. Gọi u, e là tỷ lệ bán USD và mua EUR kỳ hạn. Dòng tiền biến động theo các thành phần sau.')
table([['Thành phần','Ảnh hưởng lên dòng tiền, triệu đồng'],['USD còn mở','4.964,36 × (1 − u) × x'],['EUR còn mở','−1.149,15 × (1 − e) × y'],['Giá dầu và quy đổi','−5.834,58 × z × (1 + x)']],[201,309])
p('Giá dầu cơ sở đã nằm trong USD ròng. Dòng cuối chỉ ghi biến động giá dầu và phần tương tác với USD. Khi so với chính danh mục tại giá gốc, điểm kỳ hạn cố định triệt tiêu. So sánh mức tiền tuyệt đối giữa hai chính sách vẫn phải tính khoản này.')
h('Từ chênh lệch đến CFaR')
p('Tôi lấy số đối của phân vị 5% của 58 chênh lệch, nội suy tuyến tính. Vị trí phân vị nằm giữa kết quả xấu thứ ba và thứ tư, trọng số lần lượt 15% và 85%. Tôi cũng tính mất mát bình quân ba quý xấu nhất để nhận diện mức độ nghiêm trọng ở phần đuôi.')
p('Không nhân mức quý với căn bậc hai của thời gian. Phép thử dùng một cú sốc cho toàn kế hoạch và không xác định thứ tự thay đổi giá trong 91 ngày.',True)
note('Nguồn • history.csv, markets.csv. Hệ số hiển thị làm tròn, mã tính dùng dữ liệu đủ độ chính xác.')
page(4,'Phân rã rủi ro','Vì sao phòng hộ làm CFaR tăng?')
p('Khi giữ nguyên giá dầu, hợp đồng kỳ hạn hiện tại giảm CFaR ngoại tệ 69,33%. Khi thả nổi cả giá dầu, CFaR tổng lại tăng 1,80%. Cần xem rủi ro nào đang chi phối những quý thiếu tiền nhất.')
table([['Chỉ tiêu','Không kỳ hạn','65% / 75%','Thay đổi'],['CFaR riêng ngoại tệ','87,17','26,73','−60,44'],['CFaR tổng','1.796,84','1.829,12','+32,28'],['Bình quân ba mức mất lớn nhất','2.018,83','2.064,64','+45,81'],['Mất lớn nhất','2.097,98','2.135,82','+37,84'],['Độ lệch chuẩn tổng','908,70','908,67','−0,03']],[203,114,99,94])
h('Bốn cú sốc xấu nhất khi chưa phòng hộ')
table([['Quý lịch sử','USD','EUR','Dầu và FX','Tổng'],['I/2021','+0,86','+49,71','−2.148,55','−2.097,98'],['II/2026','−12,82','+12,12','−2.039,12','−2.039,83'],['II/2022','+90,64','+53,22','−2.062,56','−1.918,70'],['II/2016','−1,11','+28,34','−1.802,56','−1.775,34']],[110,85,85,121,109])
p('Trong quý I/2021, tỷ giá giúp bù 50,57 triệu cho phần nhiên liệu. Hợp đồng kỳ hạn lấy đi 37,84 triệu của khoản bù đó. Số liệu mô tả việc áp biến động cũ lên quy mô kế hoạch hiện tại, không phải lỗ lịch sử của doanh nghiệp.')
p('Độ lệch chuẩn của riêng thành phần dầu là 909,62 triệu, cao hơn nhiều so với 77,18 triệu của phần ngoại tệ chưa khóa. Tương quan toàn mẫu của tác động dầu với USD và EUR lần lượt gần −0,037 và −0,041. Tương quan thấp vẫn có thể đi cùng hiệu ứng bù trừ mạnh ở vài quý cực đoan.')
p('Không cộng CFaR của từng thành phần. Các phân vị có thể rơi vào những quý khác nhau. Chính việc ghép cùng thời kỳ mới giữ được quan hệ giữa dầu và ngoại tệ.',True)
note('Nguồn • History và policies.csv. Độ lệch chuẩn tính trên toàn bộ 58 cú sốc với mẫu số 58.')
page(5,'Tối ưu tỷ lệ phòng hộ','Tối ưu cho mục tiêu nào?')
p('Tôi xét 81 mức cho mỗi đồng tiền, từ 0% đến trần 80% trong workbook, bước một điểm phần trăm. Tất cả 6.561 cặp dùng cùng lịch sử, giá gốc và số lượng. Bảng dưới trình bày mức thấp nhất theo từng mục tiêu trên lưới.')
table([['Mục tiêu','USD / EUR','CFaR FX','CFaR tổng','Độ lệch chuẩn'],['CFaR tổng thấp nhất','0% / 0%','87,17','1.796,84','908,70'],['Độ lệch chuẩn thấp nhất','46% / 17%','60,04','1.808,11','908,22'],['CFaR FX thấp nhất','80% / 80%','17,43','1.832,62','908,91'],['Hiện tại','65% / 75%','26,73','1.829,12','908,67']],[153,91,75,85,106])
p('Nếu chỉ tối thiểu hóa CFaR toàn danh mục, mô hình bỏ cả hai hợp đồng. Nếu chỉ tối thiểu hóa CFaR ngoại tệ, mô hình chạm trần cả hai. Hai nghiệm đều bỏ qua khả năng giá dầu làm thay đổi chính lượng USD còn để bán.')
h('Khi giá dầu tăng 35%, lượng USD dư giảm')
p('Đầu tuần, công ty dự tính số USD còn lại sau hóa đơn và dầu ở giá gốc. Khi giá dầu tăng 35%, công ty phải mua cùng lượng nhiên liệu bằng nhiều USD hơn. Tổng chi tăng 78.666,47 USD. Số dư khả dụng còn 112.572,20 USD trong khi đã bán kỳ hạn 124.305,13 USD.')
cards([('13 / 13','Tuần bán vượt nhu cầu'),('11.733 USD','Tổng lượng phải mua bù'),('55,11%','Trần USD theo tuần yếu nhất')])
p('Trần mỗi tuần bằng 1 trừ chi phí dầu tăng thêm chia USD ròng ban đầu. Lấy mức thấp nhất qua 13 tuần cho trần chung 55,11%. Đây là điều kiện không bán vượt lượng còn dư khi số lượng, hóa đơn khác và doanh thu USD giữ nguyên.')
p('Ở 55% USD và 80% EUR, CFaR FX thấp nhất còn đạt được là 29,79 triệu. Không có cặp nào vừa đáp ứng cú sốc dầu này vừa giữ CFaR FX ở mức hiện tại 26,73 triệu.',True)
note('Nguồn • model.py và policies.csv. Cách tính bán vượt dùng dòng tiền ròng từng tuần trước khi mua bù.')
page(6,'Thử nghiệm chính sách','Đổi một phần bảo vệ tỷ giá lấy dư USD')
p('Tôi đề xuất chạy thử 50% USD và 73% EUR trên sổ theo dõi song song. Đây là nghiệm có điều kiện. Hai ngưỡng bổ sung dưới đây là lựa chọn nghiên cứu, chưa phải quy định của doanh nghiệp.',True)
p('Tôi lùi thêm 5 điểm phần trăm dưới trần USD 55,11% để dự phòng sai số dự báo, rồi giới hạn CFaR ngoại tệ ở 35 triệu. Còn 28 cặp hợp lệ. Trong số đó, 50% / 73% cho CFaR tổng thấp nhất.')
table([['Thước đo','Hiện tại','Thử nghiệm'],['USD / EUR','65% / 75%','50% / 73%'],['CFaR ngoại tệ','26,73','34,90'],['CFaR tổng','1.829,12','1.826,58'],['Bình quân ba mức mất lớn nhất','2.064,64','2.059,94'],['USD dư thấp nhất khi dầu tăng 35%','−1.299,97 USD','+671,46 USD'],['Thiếu cuối ngày lớn nhất, sốc kết hợp','3.922,87','3.984,48']],[254,128,128])
p('Đánh đổi chính là tránh mua bù USD trong tuần căng nhất. Mức giảm CFaR tổng chỉ 2,54 triệu, nhỏ hơn phần giảm 4,26 triệu của chênh lệch kỳ hạn tại giá gốc. Hai đại lượng có cơ sở khác nhau nên không thể coi 2,54 triệu là khoản tiết kiệm chắc chắn.')
h('Độ nhạy với giới hạn do ban điều hành chọn')
p('Nếu bỏ đệm 5 điểm và chỉ giữ yêu cầu không bán vượt, nâng trần CFaR FX từ 30 lên 35 rồi 40 triệu làm cặp tối ưu lần lượt thành 55% / 80%, 55% / 67% và 55% / 53%. Tỷ lệ EUR phụ thuộc mạnh vào mức độ chấp nhận rủi ro ngoại tệ.')
p('Nếu không chấp nhận nâng trần rủi ro FX, cần thay đổi cách mua dầu hoặc khớp số lượng theo tuần. Không nên tăng hợp đồng EUR chỉ để bù một sai lệch phát sinh từ chi phí USD.')
note('Nguồn • frontier.csv dùng trần không bán vượt. Phương án thử ở policies.csv áp thêm đệm 5 điểm phần trăm.')
page(7,'Kiểm tra độ ổn định','Kết luận thay đổi theo giai đoạn')
p('Tôi chia lịch sử thành hai phần, mỗi phần 29 biến động, giữ cố định quy mô kinh doanh tại mốc cuối. Mục tiêu là kiểm tra độ nhạy theo giai đoạn. Đây không phải kết quả giao dịch thời gian thực.')
table([['CFaR tổng','Q2/2012–Q2/2019','Q3/2019–Q3/2026'],['Không kỳ hạn','699,52','1.991,38'],['Hiện tại 65% / 75%','680,78','2.031,36'],['Thử nghiệm 50% / 73%','678,30','2.026,50'],['Tỷ lệ tối ưu riêng từng nửa¹','53% / 80%','0% / 0%']],[190,160,160])
p('¹ Tối thiểu hóa CFaR tổng trong trần 80%, chưa thêm các điều kiện thương mại. Nửa đầu cho thấy kỳ hạn giúp giảm CFaR. Nửa sau cho kết quả ngược lại. Có quá ít quan sát ở phần đuôi để suy ra một tỷ lệ cố định cho các quý tới.')
h('Bỏ một quý có đổi dấu chênh lệch?')
p('Tôi lần lượt loại từng quý, giữ lại 57 quan sát và tính lại CFaR. Trong 58 lần, CFaR hiện tại luôn cao hơn phương án không kỳ hạn từ 24,76 đến 40,42 triệu. Kết luận toàn mẫu không do một quý duy nhất, nhưng lại phụ thuộc giai đoạn.')
h('Thử chuyển một phần biến động dầu sang cước')
for label,x in [('Không phụ phí',1829.12),('Chia sẻ biến động dầu 50%',908.34)]:
 t(42,y,label,9.3);rect(205,y-10,x*.145,10,blue if x>1000 else teal);t(550,y,v(x),10,'B',ink,True);y+=26
y+=7
p('Giả định khách hàng chia sẻ ngay 50% biến động chi phí dầu sau quy đổi, cả tăng lẫn giảm. Tại tỷ lệ kỳ hạn hiện hành, CFaR tổng giảm còn 908,34 triệu. Mức chênh này chỉ phản ánh độ nhạy khi hợp đồng truyền dẫn đầy đủ và không có độ trễ.')
p('Trước khi dùng con số đó để giảm dự trữ tiền, cần kiểm tra kỳ chốt giá, thời điểm khách trả phụ phí và giới hạn điều chỉnh cước. Một khoản thu muộn vẫn có thể gây thiếu tiền dù bảo vệ được biên lợi nhuận.',True)
note('Nguồn • history.csv. Phụ phí tác động lên thành phần dầu và FX, giữ nguyên lượng vận chuyển và vị thế kỳ hạn.')
page(8,'Thanh khoản trong ngày','Đáy tiền mặt khác đỉnh dư nợ')
p('Dòng tiền được giả lập theo thứ tự bất lợi: thanh toán trước, thu tiền sau. Tôi dùng nguyên tắc đo mức thiếu lũy kế trong ngày của BIS [5] để tham khảo. Harbour không có dấu thời gian thực và không áp dụng chuẩn giám sát dành cho ngân hàng.')
cards([('38 ngày','Dưới sàn trước rút vốn'),('2 ngày','Âm trước rút vốn'),('0 ngày','Dưới sàn cuối ngày cơ sở')])
h('Ngày 87    Cần tiền trước khi trừ tài khoản')
table([['Diễn giải','Triệu đồng'],['Tiền đầu ngày','1.200,00'],['Chi ngoại tệ và nhiên liệu','−1.175,67'],['Phí cảng','−170,00'],['Lãi và phí ngân hàng','−0,23'],['Số dư thấp nhất trước tài trợ','−145,90'],['Hạn mức còn rút đầu ngày','1.790,40'],['Cần rút nếu giữ sàn cả ngày','1.345,90']],[350,160])
p('Muốn tránh âm chỉ cần 145,90 triệu trước lúc ghi nợ. Nếu muốn duy trì sàn 1.200 triệu suốt ngày, cần 1.345,90 triệu. Sàn gốc áp dụng cuối ngày. Duy trì sàn cả ngày là phép thử chặt hơn. Ngày 80 cũng âm 134,69 triệu trước tài trợ.')
h('Hạn mức sử dụng cao nhất vào ngày 81')
p('Dư nợ quay vòng cuối ngày 81 đạt 1.664,66 triệu, dùng 87,61% hạn mức. Còn 235,34 triệu, nhưng con số này thuộc ngày khác. Không thể lấy đáy tiền ngày 87 trừ dư địa ngày 81 để suy ra thiếu hụt.')
p('Ngân quỹ cần xác nhận giờ chốt rút vốn, số tiền thực chuyển được giữa ba tài khoản và khoản dành riêng cho lương, thuế. Nếu tiền gửi qua đêm hoặc tài khoản hạn chế chưa sẵn sàng, phải chuyển trước ngày chi thay vì dựa vào số dư hợp nhất.',True)
note('Nguồn • Daily, Accounts và Intraday. Hạn mức dùng trong ngày giả định có thể rút tức thời và trả lại sau khi thu tiền.')
page(9,'Kiểm tra sức chịu đựng','Hạn mức nào thực sự rút được?')
p('Tôi giữ tỷ lệ 65% USD và 75% EUR, bắt đầu với 2.900 triệu tiền mặt và hạn mức 1.900 triệu. Bảng đo mức thiếu lớn nhất so với sàn 1.200 triệu sau khi dùng phần hạn mức khả dụng. Cột cuối là tiền bổ sung từ ngày đầu để bảo vệ sàn cả ngày.')
table([['Kịch bản','Cuối ngày','Số ngày vi phạm¹','Trong ngày','Bổ sung đầu kỳ'],['Cơ sở','0','0','0','0'],['Thu chậm 14 ngày','708,39','7','708,99','701,82'],['USD −8%, EUR +12%','0','0','0','0'],['Dầu +35%','1.778,82','16','1.779,43','1.763,28'],['Lãi suất +4 điểm %','0','0','0','0'],['Kết hợp, rút 55%','3.922,87','58','3.923,40','3.891,80'],['Kết hợp, rút 100%','3.081,72','37','3.082,53','3.043,26']],[135,76,111,85,103])
p('¹ Đếm theo số dư cuối ngày. Kịch bản kết hợp gộp cả ba cú sốc thị trường và dời tiền thu nội địa 21 ngày. Các khoản thu ra ngoài kỳ mất khỏi dự báo. Khôi phục toàn bộ quyền rút giúp giảm 21 ngày vi phạm nhưng vẫn còn 37 ngày thiếu tiền.')
h('Ba cách bù thiếu hụt khi chỉ rút được 55%')
p('Giữ hạn mức. Bổ sung 3.891,80 triệu ngay đầu kỳ. Khoản này nhỏ hơn đáy thiếu hụt vì tiền có sớm làm giảm lãi vay và thay đổi thu nhập tiền gửi. Nếu hoãn cả 1.040 triệu chi tùy chọn, phần cần bổ sung còn 2.853,01 triệu. Phải lập lại kế hoạch trả các khoản đã hoãn sau tuần 13.')
p('Tăng hạn mức. Nếu không thêm tiền đầu kỳ hoặc hoãn chi, cần tổng hạn mức danh nghĩa 9.093,90 triệu để dùng được 5.001,64 triệu. Nếu rút được 100%, chỉ cần ký 5.001,64 triệu. Đây là các phương án thay thế, không cộng dồn.',True)
p('Tôi tìm ngưỡng bằng cách chia đôi khoảng vốn và chạy lại cả 91 ngày. Lãi vay tính trên dư nợ đầu ngày, phí cam kết trên phần khả dụng chưa rút. Nếu ngân hàng thu phí trên toàn bộ cam kết, chi phí sẽ cao hơn.')
note('Đơn vị • Triệu đồng. Nguồn • cases.csv, daily.csv và funding.csv. Dòng cuối là phép thử bổ sung ngoài sáu ca gốc.')
page(10,'Quản trị nguồn vốn','Điều kiện để phê duyệt phương án')
p('Tăng hạn mức có thể bù thiếu tiền nhưng dư địa vay khá mỏng. Bảng so sánh hai chính sách sau khi tăng hạn mức vừa đủ trong kịch bản kết hợp, với quyền rút 55%. Đơn vị tiền là triệu đồng.')
table([['Chỉ tiêu','65% USD / 75% EUR','50% USD / 73% EUR'],['Hạn mức khả dụng tối thiểu','5.001,64','5.064,09'],['Lãi và phí ngân hàng trong kỳ¹','76,01','77,03'],['Dư nợ quay vòng ngày 91','3.146,25','3.213,86'],['Đỉnh tổng nợ / EBITDA','2,422×','2,441×'],['EBITDA / lãi vay năm hóa','5,68×','5,64×']],[234,138,138])
p('¹ Gồm lãi quay vòng và phí, chưa gồm lãi khoản vay dài hạn. Hệ số trả lãi dùng EBITDA giả định 3.200 chia cho bốn lần tổng lãi quay vòng và lãi vay dài hạn trong 13 tuần. Cả hai phương án đạt ngưỡng mô hình 1,4 lần và trần đòn bẩy 2,5 lần.')
p('Với tỷ lệ thử nghiệm, EBITDA giảm khoảng 2,35% đã chạm trần nợ nếu dư nợ đỉnh không đổi. Cần thử lại khi biên vận tải co hẹp và xác nhận cách ngân hàng tính nợ trước khi dựa vào hạn mức tăng thêm.',True)
h('Quy trình đề xuất cho CFO')
p('Mỗi sáng, ngân quỹ đối chiếu số dư tự do từng ngân hàng và xác nhận lệnh chuyển trước giờ chi. Mỗi tuần, cập nhật dự báo 13 tuần, kiểm tra USD còn dư sau cú sốc dầu và báo CFO nếu tiền sau tài trợ dưới sàn. Tách riêng khoản gốc 2.750 triệu ngày 180 để chuẩn bị tái cấp vốn ngay khi lập ngân sách.')
h('Tài liệu và dữ liệu   /   Bấm để mở')
urls=["https://www.treasurers.org/ACTmedia/Treasury%27s%20role%20in%20driving%20financial%20and%20business%20strategy%20.pdf#page=19","https://www.ifn.se/en/publications/working-papers/2000-2005/635/","https://fiscaldata.treasury.gov/datasets/treasury-reporting-rates-exchange/treasury-reporting-rates-of-exchange-source","https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=m&n=pet&s=eer_epd2dxl0_pf4_rgc_dpg","https://www.bis.org/publications/201304-standards-monitoring-tools-intraday-liquidity-management","https://github.com/susayold/susayold.github.io/tree/main/finance-research/harbour"]
for i,label in enumerate(['ACT   •   Treasury’s role in driving financial and business strategy','IFN   •   Exposure-based Cash-Flow-at-Risk under Macroeconomic Uncertainty','U.S. Treasury   •   Treasury Reporting Rates of Exchange','U.S. EIA   •   U.S. Gulf Coast Ultra-Low Sulfur No 2 Diesel Spot Price','BCBS (2013)   •   Monitoring tools for intraday liquidity management','Harbour.xlsx   •   Dữ liệu phân tích trích xuất, mã Python và kiểm thử']):
 t(42,y,f'[{i+1}]   '+label,9,'B',blue);c.linkURL(urls[i],(42,842-y-4,550,842-y+12),relative=0);y+=19
note('Phạm vi • capacity.csv. Chưa mô hình hóa ký quỹ, phí rút trong ngày, tài sản bảo đảm hoặc chấp thuận của bên cho vay.')
c.save()
