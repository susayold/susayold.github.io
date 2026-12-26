"""Render the fixed 27 Dec 2026 research edition. Review prose if inputs change."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
import csv
from committee import SCENARIOS,POOLS
from finance import ROOT

for k,s in [('R',''),('B','-Bold')]:
    pdfmetrics.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
W,H=A4
navy='#102E45'; teal='#006D64'; warm='#A64125'; muted='#496373'
base='https://github.com/susayold/susayold.github.io/blob/main/corporate-credit/'
web='https://susayold.github.io/corporate-credit/?v=4#m12'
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
    txt(555,36,'V2.0     /     27.12.2026',9,True,muted,True)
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

matrix=read('committee-scenarios.csv')
def compare(lines):
    rows=[]
    for key,line in lines:
        x=next(v for v in matrix if v['scenario']==key and int(v['line'])==line and v['pool']=='verified')
        rows.append([SCENARIOS[key],str(line),n(x['dscr'],3),n(x['room']),n(x['low'])])
    grid(['Đã xác minh hàng','Vay','DSCR','Đệm trả nợ','Đáy tiền'],rows,[163,60,75,105,112])
begin('Credit-Approval-Memo.pdf','Credit Approval Memo',3)
page('TỜ TRÌNH TÍN DỤNG    /    CCCI–MWG–02','Hoãn đề nghị tài trợ hàng tồn kho','Kính trình Hội đồng tín dụng mô phỏng. Nguồn trả nợ theo pháp nhân chưa được xác nhận. Đề xuất giữ nguyên trạng thái chưa cấp mới.','committee-record.csv')
cards([('ĐỀ NGHỊ','500 tỷ'),('TRẦN GIẢ ĐỊNH','490 tỷ'),('ĐƯỢC RÚT','0 tỷ')])
head('Giao dịch xin xem xét')
grid(['Điều khoản','Cấu trúc giả định'],[
['Đối tượng','Pháp nhân vay chưa xác định. Dữ liệu tham chiếu là BCTC hợp nhất MWG.'],
['Nhu cầu','Tài trợ lô hàng riêng. Rút đủ đầu kỳ, mua hàng đồng thời.'],
['Kỳ hạn và giá','12 tháng, VND, lãi 9,50%/năm trả hàng tháng, trả gốc một lần cuối kỳ.'],
['Nguồn trả nợ chính','Tiền hoạt động sau thuế, đầu tư và vốn lưu động. Chưa tính tiền bán lô riêng.'],
['Nguồn thứ hai','Hàng giả định 818 tỷ, ứng trước 60% nếu đủ chuẩn. Chưa xác minh quyền xử lý.']],[143,372],2)
head('Ba căn cứ hoãn')
para('1. Khoản 500 vượt cơ sở vay giả định 490,80 tỷ. Khi chưa đủ chứng cứ, giá trị bảo đảm ghi nhận trong hồ sơ bằng 0.')
para('2. DSCR 1,594× phụ thuộc việc tái cấp đúng ngày 95% nợ cũ. Ở mức 80%, DSCR còn 0,703×. Cần kiểm tra bên cho vay, ngày đáo hạn và tiền thực nhận.')
para('3. Nếu chưa ghi nhận thu hồi và dùng PD giả định 1,2%, RAROC chỉ đạt 11% so với mục tiêu 15%. Giá đề xuất thiếu 40 điểm cơ bản.')
note('Kiến nghị của người phân tích ngày 27/12/2026. Không có phiếu biểu quyết, chữ ký, phê duyệt hoặc cam kết cấp vốn của tổ chức tín dụng.')
page('PHẢN BIỆN    /    CẤU TRÚC KHOẢN VAY','Vì sao chưa nên duyệt 490 tỷ?','Giảm hạn mức xử lý phần vượt giá trị ứng trước. Nguồn trả gốc cũ và quyền sử dụng tiền của pháp nhân vẫn là hai vấn đề độc lập.','committee-scenarios.csv')
compare([('Base',500),('Base',490),('Supplier',490),('Rollover',490),('Receivables',490),('Receivables',470),('Retail',470)])
para('Đệm trả nợ = CFADS trừ 1,20 lần nghĩa vụ ròng. Đáy tiền gồm lúc mở kỳ và 52 số dư cuối tuần. Các phép thử giữ nguyên lãi suất 9,50%.')
head('Có nên đề nghị lại ở mức 470 tỷ?')
para('Nếu thu tiền chậm thêm 3,1 ngày, giảm còn 470 tỷ giúp DSCR nhích lên 1,201×. Đệm 4,15 tỷ chỉ tương đương khoảng 0,009 ngày doanh thu. Chỉ cần chi phí vốn lưu động phát sinh thêm 5 tỷ là vi phạm sàn.')
head('Điều kiện kinh tế')
para('Trường hợp 490 tỷ có bảo đảm đủ chuẩn, PD 1,2% và LGD 10% cho tổn thất một năm 0,588 tỷ. Giá sàn 8,82% và RAROC 21,8% đạt yêu cầu giả định. Nếu hàng chậm bán, cơ sở vay giảm xuống 417,18 tỷ, nên phải lập lại cấu trúc.')
para('Nếu nguồn tái cấp về muộn, yêu cầu hạn mức bắc cầu đã cam kết hoặc giảm nghĩa vụ đáo hạn trước khi xem xét cấp mới. Không dùng tiền hợp nhất bị hạn chế để bù.')
note('Đề nghị trình lại phải tính lại theo chứng từ mới. Mức 470 hay 490 tỷ chỉ minh họa sức chịu đựng trong từng kịch bản.')
page('KIỂM SOÁT    /    DỰ THẢO BIÊN BẢN','Điều kiện để đưa hồ sơ trở lại','Trạng thái hiện tại là hoãn. Không có hạn mức phê duyệt, ngày hiệu lực hay ngoại lệ được chấp thuận. Hội đồng giả định chưa thực hiện biểu quyết.','PHASE4.md')
head('Hồ sơ trước khi trình lại')
grid(['Đầu mối','Bằng chứng cần có','Điểm phải kiểm tra'],[
['RM và tín dụng','Pháp nhân, mục đích, BCTC riêng, sao kê và lịch 13 tuần','Quyền sử dụng tiền, dư nợ liên quan, giới hạn và nguồn trả nợ'],
['Ngân quỹ','Thư cam kết tái cấp, số tiền và lịch nhận','Thời điểm tiền về so với từng lần trả gốc'],
['Pháp chế','Hồ sơ quyền sở hữu, tra cứu bảo đảm và thứ tự ưu tiên','Không tài trợ trùng, có quyền xử lý hợp lệ'],
['Tài sản','Hóa đơn, kiểm kê, tuổi hàng và dữ liệu bán sau kỳ','Tỷ lệ đủ chuẩn, thanh lý và giá trị sau chi phí'],
['Rủi ro độc lập','Giải trình ba cảnh báo, chạy lại kịch bản bất lợi','Xem lại giá, DSCR, sàn tiền và phương án bù thiếu']],[100,210,205],3)
head('Nếu có quyết định mới')
para('Ghi người có thẩm quyền, ngày hết hiệu lực, số tiền, điều kiện, ý kiến khác biệt và ngoại lệ. Vận hành kiểm tra hợp đồng và từng điều kiện trước rút. Nếu hồ sơ hết hạn hoặc thay đổi trọng yếu, dừng và tái trình.')
head('Theo dõi sau cấp theo đề xuất')
para('Đối chiếu tiền hàng tuần, kiểm kê hàng tháng, cập nhật DSCR hàng quý. Nếu DSCR dưới 1,20× hoặc tiền dưới 2.000 tỷ, dừng rút mới và trình phương án xử lý trong ngày. Đóng cảnh báo khi có bằng chứng và rà soát độc lập.')
note('Ngày hồ sơ gốc 26/12/2026. Bản nghiên cứu cập nhật 27/12/2026. Các ngưỡng là giả định của bài tập. Xem báo cáo tổng hợp để đối chiếu nguồn và mô hình.')
c.save()

begin('Credit-Research-V2.pdf','Corporate Credit Research',10)
page('TỔNG HỢP    /    CORPORATE CREDIT & CASH FLOW INTELLIGENCE','MWG  |  Điểm nghẽn ở ngày trả nợ','Một khoản tài trợ tồn kho 500 tỷ có thể tạo lợi nhuận cho bên cho vay nhưng vẫn không đáp ứng điều kiện tín dụng. Nghiên cứu đi từ dòng tiền doanh nghiệp đến quyết định của hội đồng.','PHASE4.md')
cards([('DSCR CƠ SỞ','1,594×'),('GIA HẠN 80%','0,703×'),('ĐỀ XUẤT','Hoãn')])
head('Kết luận điều hành')
para('Giảm quy mô từ 500 xuống 490 tỷ chỉ giúp 32 trong 20.000 đường mô phỏng mở rộng tránh vi phạm DSCR. Ngược lại, giảm tỷ lệ tái cấp một điểm phần trăm làm mất 359,17 tỷ đệm trả nợ. Trước khi đàm phán số tiền cấp mới cần xác minh lịch đến hạn.')
grid(['Trang','Câu hỏi','Phạm vi'],[
['02','Lợi nhuận có dự báo được tiền?','01–03 · Dữ liệu và thực nghiệm'],
['03–04','Tiền đến từ đâu và khi nào cạn?','04–05 · Ba báo cáo và lịch tuần'],
['05','Khoản vay chịu được cú sốc nào?','06–07 · Vốn lưu động và sức vay'],
['06–07','Điểm rủi ro có bỏ sót biến cố?','08–09 · Điểm và mô phỏng'],
['08–09','Mức giá nào đủ và ai giám sát?','10–11 · RAROC và cảnh báo'],
['10','Điều gì làm thay đổi đề xuất?','12 · Hội đồng và nguồn']],[57,234,224],3)
head('Ngày dữ liệu và phạm vi kết luận')
para('Mẫu năm 2022–2025 dùng cho phân tích thực nghiệm. Mô hình lấy FY2025 làm gốc, giữ riêng 12 tháng đến 09/2026 để giám sát. Bản dự phóng là phép thử hồi cứu, không phải dự báo được phát hành trước 2026.')
note('Hồ sơ học thuật độc lập. Số liệu hợp nhất không chứng minh tiền có thể chuyển tới pháp nhân vay. Mọi điều khoản vay, PD và giá vốn đều là giả định.')
page('01–03    /    CHỌN MẪU VÀ KIỂM ĐỊNH','Lợi nhuận hay dòng tiền kinh doanh?','Dự báo CFO năm tiếp theo lần lượt bằng CFO và lợi nhuận năm gốc. Sai số tuyệt đối bình quân (MAE) dùng doanh thu năm gốc làm mẫu số chung.','sensitivity.csv')
head('Từ 37 mã đến 102 cặp năm liên tiếp')
para('Loại HSG và CMG vì nhãn kỳ khác, HMC vì thiếu kỳ. Giữ 34 mã phi tài chính trên HOSE, gồm cả doanh nghiệp lỗ. 11 mã có ít nhất một nhãn tháng 1 năm sau. Chưa xác nhận nhãn nguồn phản ánh ngày khóa sổ pháp lý.')
sam=read('sensitivity.csv')
grid(['Mẫu / nguồn lãi','Cặp','CFO','Lãi','Δ','Khoảng 95%'],[[a,d['pairs'],n(d['mae_cfo']),n(d['mae_profit']),n(d['delta']),n(d['low'])+' đến '+n(d['high'])] for a,d in zip(['Đầy đủ · bảng tiền','Đầy đủ · tổng quan','Tháng 12 · bảng tiền','Tháng 12 · tổng quan','Không cờ · bảng tiền','Không cờ · tổng quan'],sam)],[156,46,53,53,51,156])
para('Δ = MAE của CFO trừ MAE của lãi, tính trước làm tròn, theo điểm phần trăm. Lấy mẫu lại 10.000 lần theo mã, giữ các năm cùng công ty trong một cụm. Cả sáu khoảng chứa 0. Chưa đủ bằng chứng ưu tiên một chỉ báo.')
head('Rủi ro khi lọc quá mạnh')
para('88/136 quan sát có hai dòng lợi nhuận lệch hơn 10 triệu đồng. Loại kỳ gốc có cờ làm mất 69/102 cặp. Chênh lệch tăng lên 1,30 điểm nhưng thành phần mẫu đã thay đổi. Không gán nguyên nhân khi chưa xem thuyết minh.')
note('Mẫu chủ đích, doanh nghiệp còn tồn tại và ba chuyển tiếp năm giới hạn suy rộng. FinSight được kiểm tra riêng, không gộp dữ liệu khác thị trường.')
page('04    /    TÀI CHÍNH DOANH NGHIỆP','Từ lợi nhuận đến tiền trả nợ','Mô hình ba báo cáo cho sáu đường kinh doanh. Dưới đây là cơ sở tăng doanh thu 8% rồi 5% mỗi năm, giữ biên EBIT và khấu hao, CapEx bằng 0,9% doanh thu.','projections.csv')
annual=read('projections.csv')[:3]
fields=['sales','ebit','interest','tax','profit','cfo','cfi','cff','cash','assets','liabilities','equity','cfads','service']
labels=['Doanh thu','EBIT','Lãi trả','Thuế','Lãi sau thuế','CFO','Dòng đầu tư','Dòng tài trợ','Tiền cuối năm','Tổng tài sản','Nợ phải trả','Vốn chủ','CFADS','Nghĩa vụ ròng']
grid(['Hợp nhất','2026F','2027F','2028F'],[[a]+[n(x[k]) for x in annual] for a,k in zip(labels,fields)],[185,110,110,110])
para('Năm đầu, CFO 5.115,85 cộng lại lãi 1.544,05 và 500 tiền mua lô riêng rồi trừ CapEx 1.515,62 cho CFADS 5.644,28. Tiền rút và mua hàng bù nhau. Hàng chưa giả định bán, gốc mới vẫn trả cuối năm.')
note('Thuế giả định 20% lãi trước thuế dương. Chênh lệch cân đối 0,001 tỷ từ số mở kỳ được giữ nguyên. Số âm biểu thị thiếu nguồn, không tự phát sinh thấu chi.')
page('05    /    THANH KHOẢN','Cả năm đủ tiền, có trả đúng hạn?','Kiểm tra 52 kỳ theo lịch 4–4–5 tuần mỗi quý. Cửa sổ 13 tuần tách tiền thu khách hàng, chi nhà cung cấp, vận hành, thuế, đầu tư, lãi và gốc.','weekly.csv')
cap=read('capacity.csv')
grid(['Tình huống · vay 500','Đáy tiền','Tuần đáy','Thiếu so sàn'],[[SCENARIOS[d['scenario']],n(d['low']),d['week'] if d['week']!='0' else 'Mở kỳ',n(d['gap'])] for d in cap],[208,110,86,111])
head('Kiểm tra quyền sử dụng tiền')
para('Nếu chỉ 25% tiền mở kỳ sử dụng được, số dư 1.249,98 đã thấp hơn sàn 2.000 tỷ. Mô hình vẫn giữ toàn bộ dòng hoạt động hợp nhất. Đây là phép thử giới hạn tiền sẵn có, chưa phải dự báo pháp nhân.')
head('Kiểm tra thời điểm')
para('Dời 80% tiền thu tuần 5 sang tuần 6 làm số dư giảm còn 2.622,66 tỷ, sau đó phục hồi. Nếu tái cấp đến muộn, gốc vẫn phải trả vào tuần 52. Cần thư cam kết và xác nhận thời điểm nhận tiền, kể cả chênh lệch trong ngày.')
note('Lịch giả định tích lũy hàng mùa vụ đạt 2.400 tỷ vào tháng 9 và đảo chiều cuối năm. Trước khi trình lại, thay phân bổ bằng lịch thu chi riêng có sao kê.')
page('06–07    /    VỐN LƯU ĐỘNG VÀ SỨC VAY','Đệm trả nợ bị tiêu hao như thế nào?','CFADS 5.644,28 trừ 1,20 lần nghĩa vụ ròng 3.540,59 còn dư 1.395,56 tỷ. Mỗi biến dưới đây thay đổi riêng trên kịch bản cơ sở.','capacity.csv')
head('Chi phí một đơn vị thay đổi  ·  tỷ đồng')
bars([('Thu chậm 1 ngày',461.38,'461,38'),('Tồn kho thêm 1 ngày',369.64,'369,64'),('Trả sớm 1 ngày',369.64,'369,64'),('Gia hạn giảm 1 điểm %',359.17,'359,17')],500)
para('Thu chậm dùng doanh thu / 365. Hai cú sốc còn lại về hàng và nhà cung cấp dùng giá vốn / 365. Nếu mất 3,35 ngày tín dụng nhà cung cấp, đệm còn 157,25 tỷ, tương đương 0,43 ngày tồn kho.')
head('Từ gốc đến hạn đến DSCR')
grid(['Thành phần','Tỷ đồng'],[['Gốc cũ + gốc mới','30.430,94'],['Cộng lãi','1.544,05'],['Trừ tái cấp đúng hạn','28.434,40'],['Nghĩa vụ ròng','3.540,59']],[365,150])
para('Để đạt 1,20× cần gia hạn ít nhất 91,11%. Trần dòng tiền cơ sở 1.577,66 tỷ giảm còn 473,20 tỷ khi DSO tăng 3,1 ngày. Kiểm tra từng bước 10 tỷ cùng sàn tiền, tài sản và đề nghị cho trần lần lượt 490 và 470 tỷ.')
note('Hồ sơ trước ghi 1,45×. Giữ nghĩa vụ hiện tại, CFADS tương ứng phải thấp hơn 510,42 tỷ. Chưa có lịch cũ để xác định nguyên nhân chênh lệch.')
page('08    /    XẾP NHÓM NỘI BỘ GIẢ ĐỊNH','Khi điểm tốt vẫn cần rà soát','Mỗi chỉ tiêu nhận 0–2 điểm bất lợi. Tổng 0–1 theo dõi thường, 2–3 tăng giám sát, từ 4 rà soát sâu. Điểm thô được lưu trước khi xét điều kiện bắt buộc.','grades.csv')
grades=read('grades.csv')
grid(['Kỳ / kịch bản','Nợ / EBITDA','EBIT / lãi','CFO / lãi ròng','Điểm','Nhóm cuối'],[[label,n(d['leverage']),n(d['cover']),n(d['conversion']),str(d['score']),d['band']] for label,d in zip(['2022','2023','2024','2025','2026F cơ sở','Trả sớm','Bán lẻ yếu','Gia hạn 80%','Kết hợp','DSO +3,1'],grades)],[109,89,74,102,50,91])
para('Chỉ tiêu thứ tư là biên FCF. Năm 2023, CFO / lãi ròng cao do mẫu số rất nhỏ, trong khi EBIT không đủ bù lãi tiền mặt. Năm 2024 và 2025 cùng hai điểm nhưng chuyển đổi tiền giảm từ 2,29× xuống 0,87×.')
head('Cơ chế chuyển nhóm')
para('Khi gia hạn 80%, việc trả gốc lớn làm đòn bẩy giảm còn 2,51× nhưng DSCR chỉ 0,703×. Điểm thô bằng 0 được chuyển sang rà soát sâu. Cơ chế tương tự áp dụng khi mất sàn tiền, lỗ hoặc bao phủ lãi dưới 1×.')
note('Chưa có nhãn vỡ nợ để ánh xạ điểm sang PD. Hai chỉ tiêu có chung CFO có thể phản ánh trùng một cú sốc. Điểm dự phóng không xóa cảnh báo thực tế.')
page('09    /    MONTE CARLO','Phần rủi ro ẩn trong tương quan','Mỗi cấu hình dùng 20.000 đường. Bốn mức vay dùng cùng cú sốc để đo thay đổi do quy mô. Seed 26122026. Kết quả dưới đây là tần suất mô phỏng.','stress.csv')
head('DSCR dưới 1,20× khi vay 500 tỷ')
stress=read('stress.csv')
bars([(a,float(d['below_target'])*100,pc(d['below_target'],3)) for a,d in zip(['Đối chứng','Tách yếu tố chung','Mở rộng','Bất lợi'],stress[3::4])],70)
para('Cấu hình mở rộng liên kết tăng trưởng, biên lợi nhuận, tồn kho, điều khoản thanh toán, tái cấp, lãi suất, DSO và thời điểm thu. Trong cấu hình bất lợi, yếu tố chung giảm một độ lệch chuẩn.')
grid(['Vay','Dưới 1,20×','Dưới 1×','Thiếu theo tuần','Thiếu cuối năm'],[[d['line']]+[pc(d[k],3) for k in ['below_target','below_one','weekly_gap','year_gap']] for d in stress[8:12]],[54,102,94,133,132])
para('Ở 500 tỷ, 430 đường thiếu tiền trong năm, trong đó 70 đã phục hồi cuối năm. Mức thiếu bình quân trong 1.000 đường tệ nhất là 292,17 tỷ. Tỷ lệ vi phạm ở 490 tỷ chỉ giảm 0,16 điểm phần trăm, sai số chuẩn ghép cặp 0,028 điểm.')
note('Các phân phối là giả định. Tần suất DSCR dưới sàn khác PD. Không diễn giải mức thiếu thanh khoản thành tổn thất tín dụng.')
page('10    /    HIỆU QUẢ SAU RỦI RO','Giá sàn có thay đổi quyết định?','So sánh bốn trạng thái bảo đảm tại 500 tỷ rút đủ. Giả định PD một năm 1,2%, lãi 9,50% và yêu cầu lợi nhuận trước thuế 15% trên vốn kinh tế.','pricing.csv')
prices=[d for d in read('pricing.csv') if d['line']=='500' and float(d['util'])==1 and float(d['ccf'])==.5 and float(d['pd'])==.012]
grid(['Tình trạng','Cơ sở vay','LGD','EL','Giá sàn','RAROC'],[[POOLS[d['pool']],n(d['base']),pc(d['lgd']),n(d['el']),pc(d['floor'],3),pc(d['raroc'])] for d in prices],[134,80,80,57,84,80])
head('Khoản vay chưa ghi nhận thu hồi')
grid(['Cầu nối lợi nhuận','Tỷ đồng'],[['Lãi thu trên 500 tỷ','47,50'],['Trừ chi phí huy động và vận hành','36,00'],['Trừ tổn thất kỳ vọng','6,00'],['Lợi nhuận sau rủi ro trước thuế','5,50'],['Mục tiêu trên 50 tỷ vốn kinh tế','7,50']],[382,133])
para('EAD gồm phần đã rút và phần chưa rút nhân CCF. EL = PD × LGD × EAD. Thu hồi tính sau giảm giá, chi phí xử lý và chiết khấu theo thời gian, tối đa 90% EAD. Giá trị cho vay dựa trên tỷ lệ ứng trước 60% được tính riêng.')
para('Nếu chưa đủ bằng chứng, thiếu 2 tỷ lợi nhuận so với yêu cầu, tương đương 40 điểm cơ bản. Nếu đủ chuẩn, giá có thể đạt nhưng hạn mức đề nghị vẫn vượt cơ sở vay 9,20 tỷ.')
note('Vốn kinh tế bằng 10% EAD là giả định minh họa. Đây là giá kinh tế một kỳ, không phải dự phòng IFRS 9, vốn quy định hay báo giá thật.')
page('11    /    GIÁM SÁT','Cảnh báo nào cần xử lý ngay?','Bộ dữ liệu 12 tháng tới 09/2026 chồng lấn quý IV/2025. Nợ vay giảm trong khi hàng tăng và tiền thu từ hoạt động suy yếu. Cần tách mùa vụ khỏi giảm chất lượng hàng.','watch.csv')
grid(['Quan sát','FY2025','09/2026','Kích hoạt'],[['CFO / doanh thu','3,91%','1,28%','< 2%'],['CFO / lãi ròng','0,87×','0,22×','< 0,80×'],['Hàng tồn kho','27.267','35.054','Tăng > 20%'],['Nợ vay','29.931','27.774','Theo dõi']],[176,100,105,134])
head('Yêu cầu bằng chứng')
grid(['Đầu mối','Hạn xử lý','Tài liệu cần đối chiếu'],[['Tín dụng','2 ngày','Cầu nối từ lãi sang tiền và các khoản bất thường'],['FP&A','3 ngày','Sao kê và lịch 13 tuần cập nhật'],['Tài sản','5 ngày','Tuổi hàng, kiểm kê và bán sau kỳ'],['RM','1 ngày','Xác nhận nguồn khi gia hạn dưới 95%'],['Ngân quỹ','Trong ngày','Nguồn bù khi thủng sàn tiền'],['Tín dụng','Trong ngày','Lịch nợ nếu DSCR dưới 1,20×'],['Pháp chế','Trong ngày','Kiểm tra hồ sơ trước rút']],[100,103,312],3)
para('Thời hạn tính theo ngày làm việc kể từ phát hiện. Ghi rõ người xử lý, ngày hẹn, bằng chứng, người rà soát độc lập và thời điểm đóng. Dữ liệu thiếu phải bổ sung, không mặc định đạt.')
note('Ba quan sát giữ nguyên qua chín kịch bản. Bảng 63 dòng là 63 lần kiểm tra theo quy tắc, không phải 63 sự kiện thực tế độc lập.')
page('12    /    HỘI ĐỒNG VÀ DẤU VẾT QUYẾT ĐỊNH','Điều gì có thể thay đổi kiến nghị?','Hồ sơ gốc thiếu bốn nhóm xác nhận và giải trình cảnh báo. Trước khi trình lại cần kiểm tra cả tài sản, nguồn tiền và lợi nhuận trên cùng một cấu trúc.','PHASE4.md')
compare([('Base',500),('Base',490),('Receivables',490),('Receivables',470),('Rollover',490)])
para('Trong 108 tổ hợp khi đánh dấu đủ hồ sơ, chỉ 7 vượt các phép thử để xem xét lại. Không sử dụng tỷ lệ 7/108 làm xác suất được duyệt. Mỗi kịch bản xét riêng. Kết quả cơ sở không xóa vi phạm ở kịch bản bất lợi.')
head('Phán quyết đề xuất')
para('Hoãn. Chưa thu xếp nghĩa vụ nợ cũ thì không trình cấp mới. Nếu chứng từ được bổ sung, cập nhật lại mô hình theo pháp nhân, tái định giá và lập tờ trình mới. Hợp đồng, thời hạn hiệu lực và điều kiện trước rút phải được kiểm tra độc lập.')
head('Nguồn và phương pháp  /  chọn liên kết để mở')
for label,url in [('Công bố MWG và đối chiếu BCTC','https://mwg.vn/bao-cao'),('Bảng chuẩn hóa Stock Analysis và danh mục 37 mã',base+'sources.csv'),('Phương pháp thực nghiệm, kỳ dữ liệu và mẫu',base+'PHASE1.md'),('Lịch nợ, dòng tiền, ngưỡng hòa vốn',base+'PHASE2.md'),('Cú sốc, giá và tài sản bảo đảm',base+'PHASE3.md'),('BCBS 2025, EBA mục 5.3 và tài liệu hội đồng',base+'PHASE4.md')]:
    link(40,y,label+'  ↗',url);y+=18
note('Tham khảo Credit Approval Memo để xem điều kiện trình lại. Tất cả kết quả là mô phỏng trên số liệu tổng hợp, không có quyết định của tổ chức tín dụng.')
c.save()
