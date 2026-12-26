from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
for f,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(f,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
c=canvas.Canvas('Delta.pdf',pagesize=(595,842))
c.setTitle('Delta Air Lines | Dự báo doanh thu và dòng tiền')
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
 t(42,43,'DELTA AIR LINES   /   FP&A',9,'B',teal);t(552,43,tag.upper(),9,'B',mut,True)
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
page(1,'Finance Research    /    06','Doanh thu tăng, tiền còn bao nhiêu?')
p('Tôi giữ ETS làm mốc dự báo doanh thu ngắn hạn. Khi xét ngân sách đầu tư, tôi dùng mô hình hoạt động để kiểm tra thêm giá nhiên liệu, hệ số sử dụng ghế và khả năng chuyển lợi nhuận thành tiền.',True)
cards([('18.809','Doanh thu quý IV/2026'),('896','Lợi nhuận hoạt động'),('137','Dòng tiền tự do ước tính')])
h('Khoảng cách giữa lợi nhuận và tiền mặt')
p('Trong kế hoạch quý IV, doanh thu hợp nhất cao hơn cùng kỳ 17,53%. Tuy nhiên, chi phí nhiên liệu riêng lẻ đã tăng hơn 1,8 tỷ USD. Sau đầu tư, mô hình chỉ còn 137 triệu USD dòng tiền tự do. Giá nhiên liệu tăng 13 cent mỗi gallon là đủ xóa phần này.')
p('Nếu thay giá cơ sở bằng mức 4,25 USD/gallon trong giả định Delta công bố tháng 10 [1], lợi nhuận hoạt động vẫn dương 615 triệu USD nhưng dòng tiền tự do xuống âm 144 triệu. Đây là phép thử giữ các yếu tố khác cố định.')
h('Ba quyết định cho kỳ ngân sách')
table([['Quyết định','Căn cứ định lượng'],['Giữ ETS cho một và hai quý','WAPE lần lượt 10,83% và 18,40%'],['Thử riêng Blend cho kỳ hạn bốn quý','18,99% so với 24,69% của ETS'],['Rà soát lịch chi trước khi mở rộng','Dòng tiền hòa vốn tại 4,113 USD/gallon']],[248,262])
p('Chỉ dùng kết quả đã công bố để chấm mô hình. Bản ước tính ngày 20/12/2026 được lập khi quý đã diễn ra, có thêm dữ liệu giá dầu tháng 10 và 11. Bản này chưa có kết quả thực tế để đánh giá.',True)
note('Quy ước • Triệu USD trừ khi ghi khác. Phân tích độc lập. FCF trong bài là chỉ tiêu tự tính cho kế hoạch.')
page(2,'Dữ liệu và phương pháp','Dự báo nào được phép chấm điểm?')
p('Tôi đối chiếu 44 kỳ công bố từ quý IV/2015 đến quý III/2026 với bảng dự báo lưu theo từng thời điểm. Mỗi doanh thu mục tiêu được ghép với số công bố trong bộ dữ liệu của dự án. Báo cáo quý III/2026 của Delta ghi nhận doanh thu 20.186 và lợi nhuận hoạt động 1.454 triệu USD [1].')
h('Đánh giá cuốn chiếu theo ngày công bố [3]')
table([['Kỳ hạn','Quý đích đầu tiên','Quý có kết quả','Dự báo đã chấm'],['1 quý','IV/2019','28','308'],['2 quý','I/2020','27','297'],['4 quý','III/2020','25','275'],['Tổng','11 phương pháp','80 cặp kỳ hạn – quý','880']],[100,135,137,138])
p('Thiết kế gốc bắt đầu với 16 quý và mở rộng dữ liệu sau mỗi lần Delta công bố. Tôi kiểm tra ngày phát hành tại từng mốc, ghép cùng kỳ hạn và loại 77 dòng chưa có kết quả. Nhiều phương pháp cùng dự báo một quý nên 880 sai số không phải 880 quan sát độc lập.')
h('Cách đọc kết quả')
p('Sai số bằng dự báo trừ thực tế. WAPE bằng tổng trị tuyệt đối sai số chia tổng doanh thu thực tế. Độ lệch có dấu dùng cùng mẫu số và giữ nguyên dấu sai số. Hai chỉ tiêu có thể khác xa khi sai số dương và âm triệt tiêu nhau.')
p('ETS làm trơn chuỗi có mùa vụ. Drivers tính doanh thu qua sản lượng, giá vận chuyển và nguồn thu ngoài hành khách. Overlay phối hợp 80% Drivers với 20% doanh thu kỳ gần nhất. Không có ghi chép can thiệp của chuyên gia trong dữ liệu này.',True)
p('Tôi chấm lại các dự báo đã lưu, kiểm tra công thức Overlay và mốc cùng quý năm trước. Việc này không kiểm toán toàn bộ mã huấn luyện của 11 phương pháp.')
note('Nguồn • forecasts.csv, quarters.csv. Chỉ tiêu doanh thu hợp nhất theo GAAP, không thay bằng doanh thu điều chỉnh.')
page(3,'Sai số theo kỳ hạn','Mô hình dẫn đầu thay đổi theo kỳ hạn')
p('ETS có WAPE thấp nhất trong 11 phương pháp ở kỳ hạn một và hai quý. Đến bốn quý, Blend đứng đầu trên toàn mẫu. Blend lấy trung bình đều dự báo cùng quý năm trước, Drivers và hồi quy Ridge.')
table([['WAPE toàn mẫu','1 quý','2 quý','4 quý'],['ETS','10,83%','18,40%','24,69%'],['Kỳ gần nhất','12,37%','21,60%','24,69%'],['Overlay','15,32%','22,24%','27,47%'],['Blend','16,22%','21,33%','18,99%'],['Drivers','17,44%','24,26%','29,71%'],['Cùng quý năm trước','27,08%','27,80%','24,69%']],[198,104,104,104])
h('Kỳ hạn bốn quý có một điểm dễ nhầm')
p('Khi nhìn xa đúng một năm, doanh thu gần nhất cũng chính là doanh thu cùng quý năm trước của kỳ đích. Hai mốc này trùng nhau theo định nghĩa. Trên 25 kỳ đã chấm, dự báo ETS cũng cách mốc đó dưới 0,001 triệu USD mỗi kỳ. Không nên coi ba con số giống nhau là ba xác nhận độc lập.')
h('WAPE bốn quý khi chỉ xét từ quý I/2024')
for label,x in [('SARIMA',6.47),('ETS',7.62),('Overlay',8.81),('Blend',14.94)]:
 t(42,y,label,10);rect(140,y-10,x*22,11,teal if x<8 else blue);t(548,y,str(x).replace('.',',')+'%',10,'B',ink,True);y+=25
y+=7
p('Blend mất lợi thế trên 11 quý gần nhất. SARIMA đứng đầu giai đoạn này nhưng sai số toàn mẫu ở kỳ hạn bốn quý lên tới 211,04%. Tôi sẽ điều tra những dự báo cực đoan trước khi đưa phương pháp này vào ngân sách.',True)
note('Nguồn • scores.csv. Kỳ hạn bốn quý dự báo một quý ở xa bốn kỳ, không phải tổng doanh thu cả năm.')
page(4,'Độ ổn định','Hai quý tạo ra phần lớn lợi thế')
p('Trong 11 quý từ quý I/2024, WAPE của Overlay là 4,69% so với 5,47% của ETS. Overlay thắng 6 quý và giảm tổng sai số tuyệt đối 1.425,76 triệu USD so với ETS. Riêng quý II/2024 và quý II/2025 đóng góp 2.386,56 triệu. Chín quý còn lại làm mất 960,80 triệu lợi thế.')
h('Mức giảm sai số tuyệt đối khi dùng Overlay, triệu USD')
from run import z
for q,val in z.gain.tail(11).items():
 t(42,y,q,9);rect(285+min(0,val*.153),y-9,abs(val*.153),10,teal if val>=0 else '#c35231');t(550,y,('%+.1f'%val).replace('.',','),9,'B',ink,True);y+=19
y+=13
p('Cột xanh là quý Overlay tốt hơn. Trong ba quý đầu năm 2026, cả hai mô hình đều dự báo thấp và Overlay sai nhiều hơn cả ba lần. Riêng quý III/2026, ETS dự báo thiếu 345 triệu, Overlay thiếu 1.397 triệu.')
h('Kết quả có chịu được thay đổi mẫu?')
p('Bỏ lần lượt một quý khỏi 11 quý, Overlay vẫn dẫn từ 0,14 đến 1,54 điểm phần trăm WAPE. Bỏ đồng thời hai quý II đóng góp nhiều nhất, Overlay thua 0,65 điểm. Đây là phép thử sau khi xem dữ liệu, không phải lý do loại hai quý đó khỏi hồ sơ chính.')
p('Trong 21 cửa sổ tám quý liên tiếp, Overlay chỉ dẫn ở 7 cửa sổ. Cửa sổ cuối ghi nhận ETS 4,84% và Overlay 4,99%. Các cửa sổ chồng lấn, nên tỷ lệ 7/21 không phải xác suất thắng trong tương lai.',True)
note('Nguồn • paired.csv. Lợi thế bằng |sai số ETS| trừ |sai số Overlay|. Chênh lệch tính trước khi làm tròn.')
page(5,'Chi phí sai số và khoảng dự báo','Dự báo quá cao có đắt hơn không?')
p('Nếu bán ít hơn dự kiến, hãng có thể phải gánh chi phí công suất đã cam kết. Nếu bán tốt hơn dự kiến, hãng có thể bỏ lỡ doanh thu. Tôi thử tính mỗi USD dự báo thừa gấp đôi một USD dự báo thiếu. Hệ số hai là giả định phân tích.')
table([['Tám quý cuối','MAE','Phần thừa bình quân','Điểm phạt 2:1'],['ETS','815,51','117,40','932,91'],['Overlay','840,03','106,43','946,46']],[135,95,155,125])
p('Điểm phạt bằng sai số tuyệt đối bình quân (MAE) cộng phần dự báo thừa bình quân trên tất cả các kỳ. ETS vẫn tốt hơn. Khi hệ số phạt thừa vượt khoảng 3,23 lần, Overlay mới dẫn trên tám quý này. Điểm phạt là đơn vị so sánh, chưa phải chi phí phát sinh.')
h('Khoảng 80% có đủ hẹp để lập kế hoạch?')
table([['Một quý tới','Số lần bao phủ','Độ rộng TB','Điểm Winkler'],['ETS','21/23','7.618','8.426'],['Kỳ gần nhất','21/23','7.718','8.829'],['Overlay','23/23','12.432','12.432'],['Drivers','23/23','14.244','14.244']],[143,118,121,128])
p('Sau năm kỳ có kết quả, mô hình gốc dùng sai số tuyệt đối đã quan sát để xác định biên. Điểm Winkler bằng độ rộng cộng mười lần khoảng cách ra ngoài biên nếu dự báo trượt ở mức danh nghĩa 80% [4]. Điểm thấp hơn tốt hơn.')
p('Overlay bao phủ cả 23 quý nhưng khoảng dự báo rộng hơn ETS khoảng 63%. Vì vậy tôi dùng ETS để theo dõi độ bất định doanh thu và dùng kịch bản vận hành riêng để tính nhu cầu tiền. Mẫu nhỏ chưa xác nhận độ bao phủ tương lai.',True)
note('Nguồn • scores.csv. MAE, độ rộng và điểm tính theo triệu USD. Chỉ so sánh các quý có đủ hai biên.')
page(6,'Kế hoạch quý IV/2026','Vì sao doanh thu tăng mà lãi giảm?')
p('Tôi dùng quý IV/2025 làm mốc mùa vụ [2]. Mô hình cập nhật công suất, giá vận chuyển và chi phí theo trung vị tăng trưởng cùng kỳ của ba quý gần nhất. Công suất bị giới hạn thay đổi 10%, giá vận chuyển 15%, hàng hóa 25% và doanh thu khác 35%.')
table([['Triệu USD','IV/2025 thực tế','IV/2026 ước tính','Thay đổi'],['Hành khách','12.916','14.665,8','+1.749,8'],['Hàng hóa','246','307,5','+61,5'],['Doanh thu khác','2.841','3.835,4','+994,4'],['Tổng doanh thu','16.003','18.808,7','+2.805,7'],['Nhiên liệu','2.380','4.197,0','+1.817,0'],['Chi phí ngoài nhiên liệu','12.156','13.715,3','+1.559,3'],['Lợi nhuận hoạt động','1.467','896,4','−570,6'],['Biên hoạt động','9,17%','4,77%','−4,40 điểm %']],[167,115,124,104])
h('Động lực kinh doanh phía sau con số')
p('Doanh thu hành khách bằng 73.759 triệu dặm ghế cung ứng nhân hệ số sử dụng ghế 82,31% và 0,2416 USD mỗi dặm hành khách. Thu khác tăng gần 1 tỷ USD và chạm trần tăng trưởng. Dòng này có hoạt động lọc dầu, nên cần tách tác động của giá dầu khỏi sức cầu hành khách [1, 2].')
p('Tổng chi phí tăng 3.376 triệu, vượt phần doanh thu tăng thêm 571 triệu. Để trở lại mức lãi cùng kỳ khi mọi chi phí khác đứng yên, chi phí nhiên liệu phải giảm khoảng 0,54 USD/gallon trên lượng tiêu thụ dự kiến.',True)
p('Dự báo ETS cho cùng quý là 19.390 triệu, cao hơn Drivers 582 triệu. Không thể tự động ghi toàn bộ chênh lệch đó vào lợi nhuận khi chưa biết cơ cấu doanh thu.')
note('Nguồn • plan.json, quarters.csv, forecasts.csv. Các thành phần được làm tròn riêng. Lợi nhuận dùng số hợp nhất.')
page(7,'Độ nhạy nhiên liệu','Hai mức giá hòa vốn khác nhau')
p('Mô hình dùng bình quân giá giao ngay nhiên liệu máy bay vùng Vịnh Hoa Kỳ [5]. Tháng 10 và 11 lần lượt là 4,483 và 3,799 USD/gallon. Giữ tháng 12 bằng tháng 11 cho bình quân quý 4,027. Giá này dùng để điều chỉnh chi phí thực tế mỗi gallon của quý III theo tỷ lệ thay đổi giá thị trường.')
cards([('3,983','Chi phí cơ sở / gallon'),('4,113','FCF bằng 0'),('4,834','Lãi hoạt động bằng 0')])
h('Mỗi 10 cent tăng thêm tiêu tốn khoảng 105 triệu USD')
p('Lượng tiêu thụ giữ ở 1.053,65 triệu gallon. Giá hòa vốn bằng chi phí cơ sở cộng phần đệm chia lượng tiêu thụ. Đệm lợi nhuận là 896,37 triệu USD. Đệm tiền chỉ là 136,62 triệu sau khi cộng 485 triệu chênh lệch dòng tiền hoạt động và trừ 1.244,75 triệu đầu tư.')
table([['Phép thử','USD/gallon','Lãi hoạt động','FCF tự tính'],['Kế hoạch đã khóa','3,983','896,4','136,6'],['Giá cơ sở tăng 5%','4,182','686,5','−73,2'],['Tham chiếu tháng 10 [1]','4,250','615,4','−144,4'],['Giá cơ sở tăng 10%','4,382','476,7','−283,1']],[180,102,121,107])
p('Trong công bố ngày 9/10, Delta dùng đường giá kỳ hạn ngày 2/10 và tính cả lợi ích lọc dầu khoảng 0,40 USD/gallon trong mức 4,25 USD. Tôi không trừ thêm lần nữa. Thước đo chi phí của hãng và giá quy đổi từ mô hình có thể khác phạm vi.')
p('Phép thay giá giúp xác định lúc cần rà soát ngân sách. Nó không tái tạo triển vọng lợi nhuận của Delta. Giá bán, sản lượng, thu lọc dầu và vốn lưu động đều được giữ nguyên.',True)
note('Nguồn • [1], [5], plan.json và run.py. Giá chưa làm tròn được sử dụng trong phép tính.')
page(8,'Thử sức chịu đựng','Khi giá dầu tăng và ghế trống nhiều hơn')
p('Kịch bản cầu yếu hạ hệ số sử dụng ghế 3 điểm phần trăm và giảm doanh thu mỗi dặm hành khách 4%. Giữ nguyên công suất, doanh thu hành khách giảm khoảng 1.100 triệu USD. Mô hình cho phép chi phí còn lại giảm 369 triệu theo doanh thu.')
table([['Kịch bản','Doanh thu','Lãi hoạt động','Tiền từ HĐKD','FCF'],['Cơ sở','18.809','896','1.381','137'],['Giá dầu +10%','18.809','477','962','−283'],['Cầu yếu','17.709','165','650','−594'],['Cả hai cú sốc','17.709','−254','231','−1.014']],[130,96,109,103,72])
h('FCF nếu chỉ thay hai biến và giữ giá vé mỗi dặm')
from run import grid
t(42,y,'Hệ số ghế',9,'B')
for j,label in enumerate(['Dầu −5%','Giá gốc','Dầu +5%','Dầu +10%']): t(232+104*j,y,label,9,'B',mut,True)
y+=10
for i,l in enumerate([0,-.01,-.02,-.03]):
 t(42,y+19,('%.2f%%'%(82.31038+100*l)).replace('.',','),10,'B')
 for j,f in enumerate([-.05,0,.05,.1]):
  val=grid.query('flex>0 and load_shift==@l and fuel_change==@f and yield_change==0').fcf.iloc[0]
  rect(138+104*j,y,101,28,'#d7f2e7' if val>=0 else '#fbe5dc' if val>-300 else '#f5c2af')
  t(232+104*j,y+19,('%+.1f'%val).replace('.',','),10,'B',ink,True)
 y+=31
y+=22
p('Tại giá dầu cơ sở, chỉ cần hệ số ghế giảm khoảng 1,15 điểm phần trăm là hết phần tiền dư. Mức giảm ba điểm trong bảng vẫn nhẹ hơn cú sốc cầu phía trên vì giá vé mỗi dặm chưa giảm.')
p('Nếu nhóm chi phí còn lại không giảm theo doanh thu, FCF trong cú sốc kép xuống âm 1.383 triệu. Chênh lệch 369 triệu là khoản tiết giảm cần được bộ phận vận hành xác nhận trước khi dựa vào kết quả mô hình.',True)
note('Nguồn • stress.csv. 96 tổ hợp từ 4 mức sử dụng ghế, 3 mức giá vé, 4 mức nhiên liệu và 2 giả định chi phí.')
page(9,'Kiểm định dòng tiền','Biết đúng lợi nhuận vẫn có thể sai dấu')
p('Tôi thay lợi nhuận dự báo bằng lợi nhuận hoạt động thực tế của từng quý để tách sai số chuyển đổi thành tiền. Đây là phép chẩn đoán có sử dụng kết quả đã biết. Mục tiêu là đo rủi ro còn lại ngay cả khi dự báo lợi nhuận hoàn hảo.',True)
h('Giữ nguyên quy tắc trong mô hình gốc')
p('Phần chênh giữa dòng tiền kinh doanh và lãi hoạt động lấy trung bình hai quý cùng kỳ gần nhất. Đầu tư bằng mức chi ròng bình quân bốn quý trước cho máy bay và thiết bị mặt đất. FCF ước tính bằng lãi hoạt động cộng chênh lệch rồi trừ đầu tư.')
table([['Quý IV','Chênh thực tế','Đầu tư thực','FCF thực¹','FCF ước tính²'],['2019','−430','1.072','−103','532'],['2020','−428','548','−1.834','−1.602'],['2021','292','1.218','−663','−810'],['2022','−281','2.200','−1.011','56'],['2023','−778','1.602','−1.057','−152'],['2024','177','1.310','584','−170'],['2025','793','908','1.352','−59']],[80,113,105,99,113])
p('¹ Tự tính từ dòng tiền công bố theo định nghĩa trên. ² Dùng lãi hoạt động thực tế và dự báo hai cấu phần còn lại. Trong 28 quý, sai số tuyệt đối bình quân là 1.127 triệu, sai dấu 9 lần. Riêng bảy quý IV, MAE là 736 triệu và sai dấu bốn lần.')
h('Vì sao cần xem lịch thu chi?')
p('Quý IV/2025, chênh lệch thực tế là +793 triệu so với dự tính −300,5 triệu. Chi đầu tư thực tế cũng thấp hơn 317,75 triệu. Hai khoản giải thích toàn bộ 1.411,25 triệu dự báo thiếu. Dữ liệu tổng hợp chưa cho biết nguyên nhân từng khoản.')
p('Đệm FCF hiện tại chỉ 137 triệu. Cần xem lịch thanh toán máy bay, bán vé trước và thanh toán nhà cung cấp trước khi coi đó là tiền có thể chi.',True)
note('Nguồn • cash.csv. Sai số quá khứ không phải khoảng dự báo cho kỳ tới. FCF khác chỉ tiêu điều chỉnh do Delta công bố.')
page(10,'Quyết định và nguồn dữ liệu','Quy trình cho kỳ ngân sách tiếp theo')
h('Trước khi cam kết chi đầu tư')
p('FP&A giữ bản cơ sở 20/12 và báo riêng kết quả nếu chi phí mỗi gallon vượt 4,113 USD hoặc hệ số sử dụng ghế giảm hơn 1,15 điểm phần trăm. Mỗi ngưỡng chỉ áp dụng khi yếu tố kia giữ nguyên. Nếu cả hai cùng đổi, tính lại trực tiếp trên bảng kịch bản.')
p('Ngân quỹ đối chiếu lịch giao máy bay và tiền trả trước với ngân sách tiền theo tuần. Ở mức 4,25 USD/gallon, cần cải thiện dòng tiền khoảng 144 triệu để FCF quý về 0. FCF âm không tự động đồng nghĩa thiếu thanh khoản vì chưa xét tiền đầu kỳ và nguồn vay.')
h('Sau khi Delta công bố kết quả')
p('Đối chiếu bản khóa với doanh thu và lợi nhuận hoạt động hợp nhất công bố lần đầu. Tách chênh lệch do công suất, hệ số ghế, giá vé, nhiên liệu và chi khác. Chấm bản ước tính trong quý riêng với mô hình tại ngày công bố quý trước.')
p('Đề xuất theo dõi tám quý đích từ quý I/2027 đến quý IV/2028. Lưu cả lần không điều chỉnh, chấm cùng kỳ hạn theo WAPE, độ lệch có dấu và chi phí dự báo thừa. Chỉ xem xét thay ETS khi mức cải thiện còn giữ được sau khi bỏ quý đóng góp lớn nhất và chi phí không tăng.',True)
h('Tài liệu và dữ liệu   /   Bấm để mở')
urls=["https://ir.delta.com/news/news-details/2026/Delta-Air-Lines-Announces-September-Quarter-2026-Financial-Results/default.aspx","https://ir.delta.com/news/news-details/2026/Delta-Air-Lines-Announces-December-Quarter-and-Full-Year-2025-Financial-Results/default.aspx","https://otexts.com/fpptr/tscv.html","https://otexts.com/fpptr/distaccuracy.html","https://www.eia.gov/dnav/pet/hist_xls/EER_EPJK_PF4_RGC_DPGm.xls","https://github.com/susayold/susayold.github.io/tree/main/finance-research/delta"]
for i,label in enumerate(['Delta Air Lines (09/10/2026)   •   September quarter results and outlook','Delta Air Lines (13/01/2026)   •   December quarter and full year 2025 results','Hyndman & Athanasopoulos   •   Time series cross-validation, mục 5.10','Hyndman & Athanasopoulos   •   Distributional forecast accuracy, mục 5.9','U.S. EIA   •   Gulf Coast kerosene-type jet fuel, chuỗi tháng (XLS)','Finance Research   •   Mã phân tích, dữ liệu và kiểm thử']):
 t(42,y,f'[{i+1}]   '+label,9,'B',blue);c.linkURL(urls[i],(42,842-y-4,550,842-y+12),relative=0);y+=21
y+=7
p('Dữ liệu dự án gồm 44 đường dẫn công bố, 134 giá tháng trong bản gốc và 957 dòng dự báo. Bản công khai dùng các cột cần thiết để tái lập phép chấm điểm và kịch bản [6].')
note('Phạm vi • Nghiên cứu lập kế hoạch tài chính độc lập. Các ngưỡng rà soát do tác giả đề xuất.')
c.save()
