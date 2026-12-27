(() => {
 const fields=['Điện tử','Thực phẩm','Mảng khác','Lô riêng','Doanh thu','Lãi gộp','Chi hoạt động trước khấu hao','Khấu hao','EBIT','Lãi vay','Thuế','Lợi nhuận','Tăng vốn lưu động','CFO','CapEx','Thu hồi đầu tư','CFI','CFF','Tiền cuối năm','Đầu tư ngắn hạn','Vay cuối kỳ','Tài sản','Nợ phải trả','Vốn chủ','CFADS','Nghĩa vụ gộp','Tái cấp đã nhận','Nghĩa vụ ròng','DSCR ròng ×','DSCR gộp ×','Đệm so với 1,20×','Phải thu khách hàng','Tồn kho','Hàng mua','Phải trả nhà cung cấp','DPO · ngày']
 const why={DSCR:'DSCR dưới 1,20×',buffer:'chưa đạt đệm 1,25×',cash:'đáy tiền dưới 2.200 tỷ',lot:'lô hàng thiếu tiền trả đúng hạn',pool:'vượt trần tài sản',review:'đạt kiểm tra kỹ thuật, cần xác minh hồ sơ'}
 const selected=()=>fundingCases[$('fundCase').value+$('fundLine').value]
 function window13(){
   const i=+$('fundWeek').value-1, {weeks,summary:s}=selected(), a=weeks.slice(i,i+13)
   const low=Math.min(a[0][0],...a.map(r=>r[11]))
   $('fundWindow').textContent=(i+1)+' – '+(i+13)
   $('fundLow').textContent='Đáy cửa sổ '+fmt(low)+' tỷ · Thiếu so với sàn 2.000 tỷ: '+fmt(Math.max(0,2000-low))+' tỷ. Đáy cả năm '+fmt(+s.low)+' tỷ '+(+s.week?'ở tuần '+s.week:'lúc mở kỳ')+'.'
   table('fundWeeks',['Tuần','Mở','HĐ','Gốc cũ','Vay lại','Lãi cũ','Đầu tư về','Lô ròng','Cuối'],a.map((r,j)=>[i+j+1,...[r[0],r[1],r[2]+r[3],r[4],r[5],r[6],r[9]-r[10],r[11]].map(x=>fmt(x))]))
 }
 function update(){
   const {annual,summary:s,weeks}=selected(), x=annual[0]
   const title=$('fundCase').selectedOptions[0].textContent+' · '+s.line+' tỷ'
   for(const id of ['weekChoice','lotChoice','capChoice']) $(id).textContent=title+' · Đổi phương án ↑'
   $('fundSummary').textContent='DSCR ròng '+fmt(x[28],3)+'× · Đáy tiền '+fmt(+s.low)+' tỷ · Trần kịch bản '+s.cap+' tỷ · Rút 0 tỷ.'
   function rows(id,indices){
     table(id,['Tỷ đồng','2026F','2027F','2028F'],indices.map(k=>[fields[k],...annual.map(a=>fmt(a[k],k===28||k===29?3:2))]))
   }
   rows('fundAnnual',Array.from({length:24},(_,i)=>i))
   rows('fundWC',[31,32,33,34,35,12])
   rows('fundCap',[24,25,26,27,28,29,30])
   window13()
   const events=weeks.map((r,i)=>[i+1,...[r[12],r[7],r[8],r[9],r[10]].map(v=>fmt(v))]).filter((_,i)=>i===0||i===12||weeks[i][8]||weeks[i][9])
   table('fundLot',['Tuần','Rút và mua','Tồn cuối','Phải thu','Thu về','Gốc + lãi'],events)
   $('lotNote').textContent=+s.line?'Thiếu từ dòng tiền lô tại tuần 13: '+fmt(+s.lot_gap,3)+' tỷ. '+(+s.lot_gap?'Cần nguồn khác để trả nợ.':'Thu đủ đúng hạn trong giả định.'):'Không có lô riêng.'
   $('fundVerdict').textContent='Tái cấp tối thiểu cho DSCR năm đầu: '+(s.min_roll_pct?fmt(+s.min_roll_pct)+'% mỗi kỳ. ':'100% vẫn không đủ. ')+'Trần tài sản '+fmt(+s.eligible)+' tỷ. Mức đang xét: '+s.reasons.split('+').map(k=>why[k]).join(', ')+'. Trần toàn kịch bản '+s.cap+' tỷ. Được rút 0 tỷ.'
 }
 $('fundCase').onchange=$('fundLine').onchange=update
 $('fundWeek').oninput=window13
 update()
})()
