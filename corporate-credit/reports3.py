"""Render the fixed 27 Dec 2026 research edition. Review prose if inputs change."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
import csv
from finance import ROOT

for k,s in [('R',''),('B','-Bold')]:
    pdfmetrics.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
W,H=A4
navy='#102E45'; teal='#006D64'; warm='#A64125'; muted='#496373'
base='https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/'
web='https://susayold.github.io/corporate-credit/?v=304#m12'
def read(name):
    with (ROOT/name).open() as stream:
        return list(csv.DictReader(stream))
def n(x,d=2):
    return f'{float(x):,.{d}f}'.translate(str.maketrans(',.','.,'))
def pc(x,d=2):
    return n(100*float(x),d)+'%'
def box(x,y,w,h,color):
    c.setFillColor(HexColor(color)); c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def txt(x,y,t,z=10,b=False,col=navy,right=False):
    face='B' if b else 'R'
    c.setFillColor(HexColor(col));c.setFont(face,z)
    (c.drawRightString if right else c.drawString)(x,H-y,t)
def link(x,y,title,url):
    txt(x,y,title,9,True,teal)
    c.linkURL(url,(x,H-y-4,x+pdfmetrics.stringWidth(title,'B',9),H-y+11),relative=0)
def begin(file,title,total):
    global c,doc,pages,num
    c=Canvas(str(ROOT/file),pagesize=A4,invariant=1,pageCompression=1)
    c.setTitle(title);c.setAuthor('Nguyễn Phạm Khôi Nguyên')
    doc,pages,num=title,total,0
def page(tag,title,lead,src):
    global y,num
    num+=1
    c.bookmarkPage('p'+str(num));c.addOutlineEntry(title,'p'+str(num))
    box(0,0,W,8,teal);txt(40,36,'MWG    /    CORPORATE CREDIT     +     CASH FLOW INTELLIGENCE',9,True)
    txt(555,36,'V3.0     /     27.12.2026',9,True,muted,True)
    box(40,49,515,1,'#B9CED5')
    txt(40,76,tag,10,True,teal)
    z=min(23,515/pdfmetrics.stringWidth(title,'B',1));txt(40,110,title,z,True)
    y=135
    para(lead,12,17,muted)
    box(40,773,515,1,'#B9CED5')
    link(40,792,'Nguồn  /  '+src,base+src);link(361,792,'Hồ sơ tương tác  ↗',web)
    txt(555,792,f'{num:02}   /   {pages:02}',9,True,teal,True)
    txt(40,815,'Nguyễn Phạm Khôi Nguyên    •    Tình huống giả định    •    Tỷ VND',8.6,False,muted)
    txt(555,815,doc,8.6,True,muted,True)
def para(s,z=10.6,dy=15,col=navy):
    global y
    for l in simpleSplit(s,'R',z,512):
        txt(40,y,l,z,False,col);y+=dy
    y+=10
def head(s):
    global y
    txt(40,y+4,s,12,True,teal);y+=24
def note(s):
    global y
    lines=simpleSplit(s,'B',10.4,475)
    top=max(y,748-16*len(lines)-21)
    box(40,top,515,16*len(lines)+21,'#E5F3F0');box(40,top,4,16*len(lines)+21,teal)
    for i,l in enumerate(lines):txt(55,top+21+i*16,l,10.4,True)
    y=top+16*len(lines)+21
    if y>767: raise ValueError((num,y))
    c.showPage()
def grid(headers,rows,widths,left=1):
    global y
    assert sum(widths)==515
    y-=4
    for j,row in enumerate([headers]+rows):
        face='R' if j else 'B'
        cells=[simpleSplit(str(t),face,9.3,w-15) for t,w in zip(row,widths)]
        h=13*max(map(len,cells))+12
        box(40,y,515,h,navy if j==0 else '#EFF4F7' if j%2 else '#F8FAFB')
        x=40
        for i,(cell,w) in enumerate(zip(cells,widths)):
            for k,l in enumerate(cell):
                assert pdfmetrics.stringWidth(l,face,9.3)<w-9,(num,l,w)
                txt(x+7 if i<left else x+w-8,y+16+13*k,l,9.3,not j,'#FFFFFF' if not j else navy,i>=left)
            x+=w
        y+=h
    y+=26
def cards(items):
    global y
    for i,(a,b) in enumerate(items):
        x=40+174*i;box(x,y,167,64,navy if i<2 else teal)
        txt(x+12,y+20,a,9,True,'#D0E9EB');txt(x+12,y+48,b,18,True,'#FFFFFF')
    y+=90
def bars(items,scale):
    global y
    for a,v,label in items:
        txt(40,y+5,a,9.6);box(209,y-5,245,11,'#E2EBEF')
        box(209,y-5,245*v/scale,11,teal if v<.8*scale else warm)
        txt(553,y+5,label,10,True,navy,True);y+=26
    y+=12

from committee3 import PROOF
def rows(name,**filters):
    return [r for r in read(name+'.csv') if all(r[k]==str(v) for k,v in filters.items())]
def one(name,**filters):
    r,=rows('v3-'+name,**filters)
    return r
def cases():
    a=[]
    for key,label in zip(['Base','Short','Fast','Slow','Discount','Delayed','Pool'],['Cơ sở','Vòng 9 tuần','Vòng 7 tuần','Bán tuần 17','Giảm giá 18%','Tái cấp trễ','Loại 30% rổ']):
        r=one('capacity',case=key,line=490)
        a.append([label,n(r['dscr'],3),n(r['low']),n(r['lot_gap']),r['cap']])
    grid(['Thử ở 490','DSCR ×','Đáy tiền','Thiếu thu lô','Trần'],a,[137,85,103,110,80])
def compare():
    a=[]
    for size,pool in [(500,'unverified'),(500,'verified'),(490,'verified')]:
        r=one('prices',case='Base',line=size,pool=pool,terms='standard')
        a.append([str(size)+(' · chưa rõ' if pool=='unverified' else ' · đủ quyền'),n(r['base']),pc(r['lgd'],0),n(r['el'],3),pc(r['floor'],3),pc(r['raroc'])])
    grid(['Khoản vay','Trần rổ','LGD','EL','Sàn năm','RAROC'],a,[114,83,62,68,93,95])
def checks():
    grid(['Đầu mối','Hồ sơ phải bổ sung trước khi trình lại'],[list(i[1:]) for i in PROOF],[111,404],2)
def stress():
    a=[]
    for size,mode,label in [(0,'shared','Không vay mới'),(500,'shared','500 · cơ sở'),(490,'shared','490 · cơ sở'),(490,'independent','490 · độc lập'),(490,'no_extra_delay','490 · bỏ trễ thêm'),(490,'downturn','490 · suy giảm')]:
        r=one('stress',case='Base',line=size,mode=mode)
        a.append([label,n(r['median'],3),pc(r['below']),pc(r['below_one']),pc(r['cash'])])
    grid(['Phương án','Trung vị ×','< 1,20×','< 1,00×','Thủng sàn'],a,[149,94,87,87,98])
def bridge():
    r=one('annual',case='Base',line=500,year=2026)
    grid(['Dòng tiền năm đầu','Tỷ đồng','Cách đọc'],[[label,n(r[k]),desc] for label,k,desc in [
        ('CFO','cfo','Đã trừ lãi và thuế'),('Cộng lãi','interest','Đưa về trước trả lãi'),('Trừ đầu tư','capex','Toàn bộ chi vốn'),('CFADS','cfads','Có thể dùng để trả nợ'),('Gốc và lãi gộp','gross_service','Gồm các vòng nợ cũ'),('Trừ tái cấp','refi','Phụ thuộc bên cấp vốn'),('Nghĩa vụ ròng','service','Mẫu số DSCR ròng')]], [170,108,237])
begin('Credit-Approval-Memo-V3.pdf','Credit Approval Memo',4)
page('01    /    Ý KIẾN TRÌNH HỘI ĐỒNG     •     MWG-V3-01','Hoãn đề nghị tài trợ hàng tồn kho','Đề nghị giả định trên báo cáo hợp nhất MWG. Chưa xác định được pháp nhân chịu nợ, quyền thu tiền và quyền ưu tiên đối với hàng.','v3-record.csv')
cards([('Đề nghị','500 tỷ'),('Phê duyệt','0 tỷ'),('Được rút','0 tỷ')])
head('Điều khoản đưa ra xem xét')
para('Rút một lần để mua lô hàng tăng thêm, trả gốc và lãi cuối tuần 13. Lãi suất 9,50%/năm, quy ước 13/52 năm. Thu từ lô hàng là nguồn trả chính. Phương án dự phòng phải có cam kết riêng, chưa ghi nhận giá trị tiền gửi có thể giải tỏa.')
compare()
head('Vì sao chưa thể chấp thuận có điều kiện?')
para('Rổ giả định 818 tỷ với tỷ lệ ứng trước 60% chỉ hỗ trợ được 490,80 tỷ. Ngay cả khi xác minh đầy đủ, đề nghị vượt 9,20 tỷ. Nếu chưa chứng minh quyền xử lý, giá sàn làm tròn lên là 9,91% và giá trị bảo đảm được tính bằng 0.')
para('Mức 490 tỷ là điểm cao nhất của lưới bước 10 tỷ ở cơ sở. Lợi suất tốt hơn sau xác minh vẫn phụ thuộc lịch tái cấp của nợ hiện hữu. Yêu cầu thẩm định lại cả hạn mức lẫn dòng tiền trước khi biểu quyết.')
note('Ý kiến nghiên cứu ngày 27/12/2026. Không có phê duyệt, thời hạn rút vốn hay cam kết tài trợ phát sinh từ hồ sơ này.')
page('02    /    CẤU TRÚC GIAO DỊCH','Tiền có về trước ngày trả nợ?','Lãi trên 500 tỷ là 11,875 tỷ. Phần thu vượt nghĩa vụ chỉ bằng 28,125 tỷ trước các chi phí ngoài giả định.','v3-annual.csv')
grid(['Thời điểm','Giao dịch','Vay 500','Vay 490'],[
['Tuần 1','Giải ngân và thanh toán nhà cung cấp','500,00','490,00'],
['Tuần 9','Bán với giá vốn cộng 8%','540,00','529,20'],
['Tuần 10','Thu về tài khoản kiểm soát','540,00','529,20'],
['Tuần 13','Gốc cộng lãi','511,875','501,638'],
['Còn lại','Thu trừ nghĩa vụ','28,125','27,563']],[95,238,91,91],2)
head('Kiểm soát luồng tiền')
para('Chỉ xem xét thanh toán trực tiếp cho nhà cung cấp sau khi đối chiếu đơn hàng, hóa đơn và phiếu nhập. Theo dõi hàng bán theo mã và khớp tiền về với sao kê. Không dùng lại cùng một khoản thu để chứng minh nguồn trả cho khoản vay khác.')
head('Khoảng chịu đựng rất hẹp')
para('Giá bán có thể giảm tối đa 5,21% so với kế hoạch trước khi thiếu gốc và lãi. Giảm 18% khiến lô 490 chỉ thu 433,94 tỷ và thiếu 67,69 tỷ. Nếu tuần 10 chưa thu, yêu cầu lịch thu mới và kiểm tra ngay nguồn bù trước tuần 13.')
para('Rổ bảo đảm giả định tách khỏi lô được tài trợ. Để bảo đảm 490 tỷ cần ít nhất 816,67 tỷ hàng đủ chuẩn. Chỉ cần loại thêm hơn 1,33 tỷ khỏi 818 tỷ là có thể thiếu bảo đảm. Phải rà hàng trùng quyền, hàng gửi bán và quyền thu hồi của nhà cung cấp.')
note('Nếu hàng chưa bán đúng hạn, phải chứng minh khả năng trả toàn bộ 501,64 tỷ ở phương án 490. Không giả định gia hạn tự động.')
page('03    /    Ý KIẾN PHẢN BIỆN','Giảm 10 tỷ có xử lý được rủi ro?','DSCR ròng cơ sở tăng từ 1,298× lên 1,301×. Khả năng vay lại và thời gian thu tiền có sức chi phối lớn hơn thay đổi quy mô này.','v3-capacity.csv')
cases()
head('Phản biện của bộ phận rủi ro')
para('Tại 490 tỷ, 40,14% đường mô phỏng có DSCR dưới 1,20× so với 40,55% tại 500 tỷ. Với vòng 7 tuần, con số ở 490 tăng lên 68,98%. Đây là tần suất có điều kiện theo giả định mô hình. PD năm 1,20% của hạng B là đầu vào định giá riêng.')
para('Nếu tiền tái cấp về chậm theo kịch bản Delayed, đáy tiền âm 129,66 tỷ. Cần ít nhất 2.129,66 tỷ để trở về sàn 2.000 tỷ hoặc 2.329,66 tỷ để đạt mức đệm 2.200 tỷ, chưa tính phí và lãi nguồn bù.')
head('Điểm cần chất vấn')
para('Đề nghị Treasury chứng minh nguồn dự phòng không cùng phụ thuộc vào ngân hàng đang tái cấp. Nếu nguồn bù là nợ, phải đưa cả lãi và gốc mới vào lịch, tính lại DSCR và kiểm tra các cam kết chéo.')
note('Dù bán trễ vẫn cho DSCR năm 1,301×, lô hàng thiếu toàn bộ tiền trả tuần 13. Hội đồng cần xem riêng nghĩa vụ đúng ngày.')
page('04    /    HỒ SƠ VÀ THẨM QUYỀN','Bảy nhóm bằng chứng còn mở','Trạng thái gốc 0/7. Mỗi đầu mối nộp chứng từ có ngày hiệu lực, người kiểm tra độc lập và tệp đối chiếu cho đúng pháp nhân.','v3-record.csv')
checks()
head('Quy trình đề xuất khi nhận hồ sơ mới')
para('Credit lập phiên bản mới và lưu thay đổi về giá, lịch nợ, bên vay và tài sản. Risk tái lập kết quả và ghi ý kiến khác biệt. Thư ký ghi người có thẩm quyền, xung đột lợi ích, phiếu biểu quyết, điều kiện, ngày hết hiệu lực và lý do quyết định.')
para('Nếu sau này được duyệt riêng, Operations kiểm tra điều kiện trước rút và đối soát chứng từ. Theo dõi số dư hằng ngày, hàng và tái cấp hằng tuần. Thiếu trần, thiếu tiền lô hoặc DSCR dưới 1,20× phải báo ngay trong ngày, dừng rút và chuyển Risk.')
para('Khi thay đổi trọng yếu hoặc có đề nghị miễn điều kiện, trình lại cấp có thẩm quyền. Trạng thái hồ sơ chỉ được đóng sau khi người soát xét kiểm tra bằng chứng khắc phục.')
note('Không có miễn trừ hay chữ ký giả lập. Bộ chọn trên website chỉ thử tác động của bằng chứng, không thay đổi phiếu hoãn này.')
c.save()
begin('Credit-Research-V3.pdf','Corporate Credit Research',10)
page('01    /    KẾT LUẬN THẨM ĐỊNH','MWG và rủi ro sau một tỷ số đẹp','Khoản vay hàng tồn kho giả định 500 tỷ, kỳ hạn 13 tuần. Khả năng trả nợ phụ thuộc vào lịch vay lại và ngày thu tiền của lô hàng.','v3-committee.csv')
cards([('DSCR ròng năm đầu','1,298×'),('DSCR gộp','0,058×'),('Đề xuất','Hoãn')])
head('Ba quyết định cần tách riêng')
para('Doanh nghiệp có tạo tiền? Dòng tiền hoạt động dự phóng 5.919,76 tỷ, đủ trang trải chi đầu tư. Mức này được tính trên số hợp nhất. Chưa xác minh công ty nào được giữ tiền và trả nợ.')
para('Khoản vay có phù hợp? Giá trị hàng đủ chuẩn cần đạt 833,33 tỷ mới hỗ trợ 500 tỷ ở tỷ lệ 60%. Rổ giả định thiếu 15,33 tỷ hàng, tương đương 9,20 tỷ hạn mức. Chưa xác minh quyền ưu tiên nên trần ghi nhận hiện tại bằng 0.')
compare()
para('Có đáng nhận rủi ro? Với quyền xử lý giả định đầy đủ, lợi suất sau điều chỉnh rủi ro (RAROC) vượt mục tiêu 15%. Tuy vậy, chỉ cần vòng tái cấp nợ cũ rút ngắn còn 7 tuần, trần cho vay mới về 0. Lợi suất cao không giải quyết lịch trả nợ.')
head('Phạm vi sử dụng')
para('Nghiên cứu học thuật dùng số hợp nhất cuối 2025 làm gốc. Mô phỏng 2026–28 và đối chiếu riêng với số 9 tháng 2026. Tất cả giá, điều kiện vay và tiêu chí quyết định do tác giả giả định.')
note('Tài liệu đi kèm là Credit Approval Memo V3. Hồ sơ tạm hoãn, chưa phát sinh hạn mức hay quyền giải ngân.')
page('02    /    MODULE 01–03     •     CHẤT LƯỢNG DỮ LIỆU','Lợi nhuận dự báo được bao nhiêu tiền?','Từ 37 mã, giữ 34 doanh nghiệp đủ bốn kỳ 2022–25. So sánh dự báo biên CFO năm tiếp theo trên cùng 68 cặp của hai năm đích.','forecast-review.csv')
a=rows('forecast-review',sample='all',basis='net_margin',window='both')
grid(['Quy tắc','MAE','Trung vị |e|','RMSE','Sai lệch'],[[label]+[n(r[k],3) for k in ('mae','medae','rmse','bias')] for label,r in zip(['CFO gần nhất','Biên lãi','Bình quân 50/50','Ridge 2','Ridge 6'],a)],[142,86,111,86,90])
head('Sai số tính bằng điểm phần trăm doanh thu')
para('Ridge 6 giảm sai số tuyệt đối bình quân 0,110 điểm so với phối hợp đều biên CFO và biên lãi. Khoảng 95% của chênh lệch trải từ −1,43 tới +1,15. Khi chỉ giữ mã có đủ bốn nhãn tháng 12, chênh lệch đổi dấu thành +0,26. Chọn 50/50 làm mốc kiểm tra chéo.')
para('Trong 102 cặp có thể dùng cho quy tắc cố định, sai số 50/50 là 7,80 điểm. Mẫu 68 cặp dành cho so sánh có huấn luyện theo thời gian. Không ghép hai mẫu để xếp hạng.')
head('Ranh giới bằng chứng')
para('26 nhãn tháng 1 có tài liệu đối chứng cho ngày kết thúc 31/12. Trong 136 kỳ, 88 kỳ có hai trường lợi nhuận chênh trên 0,01 tỷ, 78 kỳ cần rà trước. Chỉ 5 kỳ có ngày công bố đã đối chiếu, chưa có bản lưu dữ liệu tại thời điểm dự báo.')
note('Kết quả hồi cứu trên mẫu chủ đích. Không đủ căn cứ khẳng định mô hình học máy tốt hơn hay dùng sai số dự báo để suy ra tỷ lệ vỡ nợ.')
page('03    /    MODULE 04     •     BA BÁO CÁO','Từ doanh thu đến tiền giữ lại','Năm 2025, lợi nhuận thuộc cổ đông công ty mẹ là 7.033,73 tỷ. Cộng 38,89 tỷ của cổ đông không kiểm soát được 7.072,62 tỷ toàn nhóm.','v3-annual.csv')
a=rows('v3-annual',case='Base',line=500)
grid(['Chỉ tiêu hợp nhất','2026F','2027F','2028F'],[[label]+[n(r[k]) for r in a] for k,label in [('sales','Doanh thu'),('ebit','EBIT'),('profit','Lợi nhuận sau thuế'),('cfo','CFO'),('capex','Chi đầu tư'),('cash','Tiền cuối năm'),('debt','Dư nợ'),('equity','Vốn chủ sở hữu')]], [170,115,115,115])
head('Điều gì giải thích chênh lệch?')
para('CFO 2025 đạt 6.096,14 tỷ, thấp hơn lãi hợp nhất 976,48 tỷ. Trong mô hình năm 2026, khấu hao 1.904,02 tỷ bù được 1.476,57 tỷ vốn lưu động tăng thêm. Lợi nhuận cộng khấu hao trừ phần vốn bị giữ lại cho CFO khoảng 5.919,76 tỷ.')
para('Giả định doanh thu công nghệ tăng 6%, thực phẩm 13% và phần còn lại 4%. Khoản vay mua thêm hàng 500 tỷ giúp bán thêm 540 tỷ trong năm đầu. Nếu lượng bán chỉ thay thế doanh số sẵn có, phải bỏ phần doanh thu và giá vốn tăng thêm.')
para('Dự báo sau năm đầu phụ thuộc mạnh vào lịch tái cấp và biên hoạt động. Tăng tiền cuối kỳ không chứng minh doanh nghiệp có thể thanh toán từng ngày.')
note('Khi có hồ sơ thực, cần lập lại ba báo cáo cho từng pháp nhân, loại giao dịch nội bộ và chỉ ghi nhận phần tiền có thể chuyển hợp lệ.')
page('04    /    MODULE 05     •     ĐỐI CHIẾU NGOÀI KỲ','Dư nợ gần đúng, luồng vay lệch lớn','So sánh số lũy kế và số dư cuối quý III/2026 đã đính chính với 39 tuần mô hình không cấp mới. Hai lịch có thể cho số dư gần nhau.','v3-9m.csv')
a=rows('v3-9m',tenor=13)
grid(['Chỉ tiêu','Công bố','13 tuần','7 tuần'],[[label,n(r['actual']),n(r['model']),n(one('9m',tenor=7,metric=r['metric'])['model'])] for label,r in zip(['Tiền vay vào','Trả gốc','Dư nợ','Tiền','Đầu tư ngắn hạn'],a)],[152,121,121,121])
head('Phần sai số bị triệt tiêu')
para('Ở nhịp 13 tuần, tiền vay vào thấp hơn thực tế 34.530,96 tỷ và gốc trả thấp hơn 34.939,27 tỷ. Hai sai lệch ngược tác động lên số dư nên nợ cuối kỳ chỉ cao hơn 408,31 tỷ. Kiểm định riêng số dư sẽ bỏ sót mức độ phụ thuộc vốn quay vòng.')
para('Nhịp 7 tuần thu hẹp sai số dòng vay, nhưng tiền vẫn thấp hơn 3.117,22 tỷ. Đầu tư ngắn hạn thấp hơn 19.440,59 tỷ ở cả hai nhịp. Cần giải trình nguồn hình thành, kỳ hạn, cầm cố và chi phí tất toán từng khoản trước khi tính thanh khoản.')
head('Yêu cầu cho lần chạy tiếp theo')
para('Đối chiếu từng giấy nhận nợ, khoản UPAS, ngày trả và ngày tiền tái cấp thực về. Đo cả số dư trong ngày. Mô hình hiện quan sát đầu kỳ và cuối tuần nên có thể bỏ sót thiếu hụt trong phiên.')
note('Nhịp 7 tuần được chọn sau khi xem dữ liệu. Đây là phép thử bất lợi có cơ sở đối chiếu, chưa xác định kỳ hạn hợp đồng thực tế.')
page('05    /    MODULE 06–07     •     SỨC VAY','Mẫu số quyết định cách đọc DSCR','Tại 500 tỷ, cùng một dòng tiền trả nợ cho hai tỷ số cách rất xa nhau. Phần chênh đến từ 88.524,47 tỷ được giả định vay lại trong năm.','v3-annual.csv')
bridge()
head('Khoảng cách tới ngưỡng')
para('CFADS chia nghĩa vụ gộp bằng 0,058×. Sau khi trừ gốc tái cấp khỏi mẫu số, DSCR lên 1,298×. Với mục tiêu 1,20×, dư địa dòng tiền là 402,06 tỷ. Nếu dùng ngưỡng thẩm định 1,25× thì chỉ còn 196,04 tỷ.')
para('Tỷ lệ tái cấp cơ sở là 98,50% mỗi lần đáo hạn. Ở khoản 500 tỷ, điểm thấp nhất trên lưới để giữ DSCR 1,20× là 98,12%. Biên chỉ 38 điểm cơ bản. Hạ hạn mức còn 490 tỷ chỉ giảm yêu cầu xuống 98,11%.')
para('Không cộng giải ngân mới vào CFADS. Không dùng tỷ số gộp như một yêu cầu tất toán toàn bộ dư nợ luân chuyển bằng tiền kinh doanh trong năm.')
note('Lịch chia nợ thành bảy đợt là giả định. Thuyết minh 24.1 của BCTC 2025 cho khoảng đáo hạn, chưa cho lịch rút lại của từng khế ước.')
page('06    /    MODULE 06–07     •     KIỂM TRA NGƯỢC','Một ngày chậm thu có thể xóa dư địa','Duyệt 51 mức từ 0 tới 500 tỷ, cách nhau 10 tỷ, cho từng kịch bản. Mỗi mức phải đạt đồng thời DSCR 1,25×, đáy 2.200 tỷ, thu lô đủ và vừa trần hàng.','v3-capacity.csv')
cases()
head('Tác động riêng tại khoản 500 tỷ')
bars([('Chậm thu một ngày',461.70,'461,70 tỷ'),('Thêm một ngày kho',332.25,'332,25 tỷ'),('Trả sớm một ngày',375.50,'375,50 tỷ')],500)
para('Dư địa 402,06 tỷ tới DSCR 1,20× chỉ tương ứng 0,871 ngày thu tiền. Thêm một ngày kho làm tăng mua hàng và đồng thời tăng phải trả. Vì thế không thể cộng cơ học các ngưỡng riêng để xác định mức chịu đựng chung.')
para('Trần 240 tỷ ở vòng 9 tuần là kết quả sàng lọc dòng tiền. Muốn đề xuất mức đó cần định giá và kiểm tra riêng vì lưới giá hiện chỉ xét 490 và 500 tỷ.')
note('Trần 0 biểu thị không có mức dương đạt yêu cầu. Ở vòng 7 tuần, DSCR nợ hiện hữu 1,220× đã thấp hơn đệm thẩm định.')
page('07    /    MODULE 08–09     •     RỦI RO DOANH NGHIỆP','Hạng B chưa đủ để kết luận an toàn','Trước khoản mới, nợ trên EBITDA là 2,73×, EBIT trên lãi 5,76× và biên CFO 3,50%. Mảng lớn nhất đóng góp 68,42% doanh thu.','v3-stress.csv')
para('Điểm ban đầu cho hạng A. Thiếu bằng chứng quản trị và chuyển tiền giới hạn hạng ở B. Nhịp 7 tuần đẩy xuống C do thiếu đệm nợ cũ. Hạng D trong các tình huống căng thẳng là tín hiệu xem xét, không xác nhận sự kiện vỡ nợ.')
head('20.000 đường mỗi cấu hình • trung vị DSCR và tần suất vi phạm')
stress()
para('Ở 500 tỷ, 6,715% tổng số đường thủng sàn 2.000 tỷ trong năm rồi phục hồi cuối kỳ. Trong 5% đường thiếu tiền nặng nhất, mức thiếu bình quân đạt 3.256,06 tỷ. Cần theo dõi điểm thấp nhất trong kỳ thay vì chỉ số cuối năm.')
para('Giảm 500 xuống 490 giúp giảm 0,410 điểm phần trăm số đường dưới 1,20×, sai số chuẩn ghép cặp 0,045 điểm. Ở 490, bỏ trễ bổ sung kéo tỷ lệ thủng sàn từ 10,41% về 0,73%. Kết quả nhạy với cách mô tả thời điểm cấp lại.')
note('Các cú sốc cùng nhân tố, tách nhân tố và suy giảm là lựa chọn mô hình. Sai số lấy mẫu nhỏ không loại trừ sai số giả định.')
page('08    /    MODULE 10     •     GIÁ VÀ VỐN','Khi nào 9,50% đủ bù rủi ro?','PD giả định năm 1,20% chuyển sang kỳ 13 tuần bằng 1 − (1 − PD)^(13/52), tương ứng 0,3014%. EL bằng PD kỳ nhân LGD và EAD.','v3-prices.csv')
compare()
head('Kinh tế của phương án 490 tỷ khi đủ quyền')
para('Thu lãi 11,6375 tỷ, trừ chi phí vốn nội bộ 7,9625 tỷ, chi phí vận hành 0,8575 tỷ và tổn thất kỳ vọng 0,1477 tỷ. Thu nhập điều chỉnh 2,6698 tỷ chia cho 49 tỷ vốn phân bổ và 0,25 năm cho RAROC trước thuế 21,79%.')
a=rows('v3-prices',case='Base',line=490,pool='verified')
grid(['Thử độ nhạy','EAD','Vốn','Sàn năm','RAROC'],[[label,n(r['ead']),n(r['capital']),pc(r['floor'],3),pc(r['raroc'])] for label,r in zip(['Rút đủ','PD ×2 và vốn 15%','Rút 60%, CCF 50%','Rút 60%, CCF 100%'],a)],[165,75,75,100,100])
para('Giá trị thu hồi giả định chiết khấu một năm sau giảm giá 25% và phí 10%, giới hạn ở 90% EAD. Trần ứng trước dùng tỷ lệ riêng 60%. Khi rút một phần, phí cam kết 0,30% trên phần chưa rút không đủ duy trì mục tiêu 15%.')
note('Vốn phân bổ, PD và chi phí là giả định nghiên cứu. Không sử dụng kết quả làm báo giá thực, vốn pháp định hoặc dự phòng kế toán.')
page('09    /    MODULE 11     •     CẢNH BÁO SỚM','Chi phí của một cảnh báo nhạy hơn','Kiểm tra biên CFO hiện tại thấp hơn ngưỡng để phát hiện CFO âm năm sau. Trong 102 cặp có 16 trường hợp đích, không có nhãn vỡ nợ.','v3-alert-validation.csv')
grid(['Ngưỡng','Đúng dương','Báo nhầm','Bỏ sót','Độ nhạy','Chính xác¹'],[[r['threshold']+'%',r['tp'],r['fp'],r['fn'],pc(r['recall'],1),pc(r['precision'],1)] for r in rows('v3-alert-validation',target='all')],[70,101,85,72,85,102])
para('¹ Tỷ lệ đúng trong số cảnh báo. Tăng ngưỡng từ 2% lên 4% nâng số hồ sơ phải xem từ 30 lên 35, phát hiện thêm 4 trường hợp và tăng 1 báo nhầm. Đề xuất thử 4% ở danh sách rà soát song song, giữ quy tắc hiện hành cho đến khi kiểm tra trên kỳ mới.')
head('Quy trình theo dõi đề xuất')
grid(['Tín hiệu','Đầu mối','Hành động'],[
['DSCR < 1,20× hoặc tiền < 2.000','Credit / Treasury','Dừng ngay, tính lại lịch và kiểm tra nguồn bù'],
['Thiếu thu lô hoặc thiếu tài sản','Collections / Legal','Đối soát trong ngày, dừng rút'],
['Tái cấp dưới yêu cầu hoặc thiếu lợi suất','RM / Pricing','Trong 1 ngày, cập nhật cam kết hoặc rà giá'],
['Biên CFO < 2% hoặc kho tăng trên 20%','Credit / Collateral','Rà dòng tiền trong 2 ngày, kho trong 5 ngày']],[176,123,216],3)
para('Mỗi lần xử lý cần ghi ngày, chủ sở hữu, chứng từ và người kiểm tra. Xác nhận đã nhận cảnh báo chưa đủ để đóng sự kiện.')
note('Các thời hạn là đề xuất nội bộ cho tình huống. Chỉ chỉ báo biên CFO được thử hồi cứu tại đây. Tám chỉ báo khác cần lịch sử sự kiện.')
page('10    /    MODULE 12     •     KẾT LUẬN VÀ NGUỒN','Điều kiện để mở lại hồ sơ','Trong 544 phương án vay, nếu giả lập đủ bảy xác nhận, 136 vẫn hoãn vì rổ chưa xác minh, 407 cần cấu trúc lại và một phương án có thể trình lại.','V3-PHASE4.md')
head('Một phương án qua sàng lọc')
para('Cơ sở, 490 tỷ, rổ đã xác minh, rút đủ và vốn phân bổ 10%. Tần suất dưới ngưỡng khi suy giảm là 82,56%. Trước khi xem xét, Risk phải chất vấn nguồn bù ở vòng 7 tuần, độc lập xác nhận lịch vay lại và yêu cầu tái chạy khi thay đổi cấu trúc.')
para('Số tổ hợp phản ánh thiết kế lưới. Không suy diễn tỷ lệ chấp thuận thực tế. 17 trường hợp không vay chỉ theo dõi dư nợ cũ. Phiếu gốc ghi hoãn, không có chữ ký hoặc ủy quyền.')
head('Dữ liệu gốc và khung tham khảo • bấm vào từng dòng')
import re
urls=re.findall(r'https://staticfile[^)]+', (ROOT/'V3-PHASE2.md').read_text())
for name,url in [('MWG   /   Báo cáo hợp nhất kiểm toán 2025, thuyết minh 24',urls[0]),('MWG   /   Đính chính BCTC hợp nhất quý III năm 2026',urls[1]),('BCBS   /   Principles for the management of credit risk, 2025','https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk'),('EBA   /   Loan origination and monitoring, mục 5.3','https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=50'),('OCC   /   Asset-Based Lending, kiểm tra hàng bảo đảm','https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/asset-based-lending/pub-ch-asset-based-lending.pdf#page=29'),('Hồ sơ phân tích   /   Từ nguồn đến quyết định',base+'README.md')]:
    link(40,y,name,url);y+=22
head('Giới hạn sử dụng')
para('BCBS định hướng phân quyền và kiểm tra độc lập. EBA gợi ý ghi rõ quyết định, điều kiện và hiệu lực. OCC hỗ trợ cách kiểm tra hàng và trần tài trợ. Không suy ra ngưỡng số của dự án từ các tài liệu này hay kết luận tuân thủ pháp luật Việt Nam.')
note('Hành động đề xuất là thu đủ hồ sơ pháp nhân, tái thẩm định và trình quyết định mới. Chưa có phương án được phép rút vốn.')
c.save()
