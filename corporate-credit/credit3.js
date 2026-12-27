;(()=>{
 const {grades,stress,prices,watch,rules}=creditStudy
 const pct=(v,d=2)=>fmt(v*100,d)+'%'
 const labels={shared:'Cùng nhân tố',independent:'Tách nhân tố',no_extra_delay:'Tắt trễ bổ sung',downturn:'Suy giảm'}
 const reasons={existing_DSCR:'DSCR nợ cũ dưới 1,20×',existing_cash:'tiền dưới sàn',earnings:'lợi nhuận hoặc lãi vay',existing_buffer:'thiếu đệm nợ cũ',score:'theo điểm',evidence_floor:'thiếu bằng chứng quản trị và chuyển tiền'}
 const metrics=['CFO / doanh thu','Tăng tồn kho','DSCR','Đáy tiền','Tỷ lệ tái cấp','Thiếu thu từ lô','Trần tài sản','RAROC','Hồ sơ pháp nhân']
 const status={NA:'Không áp dụng',Review:'Rà soát',Stop:'Dừng',Clear:'Trong ngưỡng',Missing:'Thiếu dữ liệu'}
 function paint(){
   const id=$('case3').value, line=$('size3').value, no=line==='0', k=id+line
   const key=k+(no?'nonenone':$('pool3').value+$('terms3').value)
   const g=grades[id],m=stress[k],q=prices[key]
   for(const n of [9,10,11])$('pick'+n).textContent=$('case3').selectedOptions[0].textContent+' · '+line+' tỷ · Đổi phương án ↑'
   $('band3').textContent='Hạng sơ bộ '+g.raw+' → '+g.band+' · PD giả định '+pct(+g.pd_year)+'/năm · '+g.reason.split('+').map(v=>reasons[v]).join(', ')+'.'
   table('drivers3',['Trước cấp mới','Chỉ tiêu','Điểm'],[
     ['Nợ / EBITDA',fmt(+g.lev)+'×',g.leverage],['EBIT / lãi',fmt(+g.ic)+'×',g.cover],
     ['CFO / doanh thu',fmt(+g.cfo_pct)+'%',g.cash],['Tỷ trọng mảng lớn nhất',pct(+g.share),g.concentration],
     ['Quản trị và chuyển tiền','Chưa xác minh','Giới hạn hạng'],
     ['DSCR hiện hữu',fmt(+g.existing_dscr,3)+'×','Kiểm tra riêng'],['Đáy tiền',fmt(+g.existing_low)+' tỷ','Kiểm tra riêng']])
   table('matrix3',['Mô phỏng','DSCR P5','Dưới 1,20×','Thiếu tiền','Thiếu thu lô','Bất kỳ'],Object.entries(m).map(([j,a])=>[labels[j],fmt(a[1],3),pct(a[2]),pct(a[3]),no?'—':pct(a[5]),pct(a[6])]))
   const a=m.shared
   $('tail3').textContent='Cùng nhân tố · '+pct(a[4])+' số đường thiếu trong năm nhưng đủ cuối năm. Thiếu bình quân của 5% đường xấu nhất '+fmt(a[7])+' tỷ. Sai số chuẩn tỷ lệ dưới 1,20× là '+fmt(a[8]*100,3)+' điểm %. '+(line==='500'?'Ở 490 tỷ, tỷ lệ này là '+pct(stress[id+'490'].shared[2])+'.':'Chênh lệch so với 500 tỷ là '+fmt(-100*a[9],3)+' điểm %.')
   $('pool3').disabled=$('terms3').disabled=no
   if(no){
     $('price3').textContent='Không phát sinh khoản vay để định giá.'
     $('bridge3').innerHTML=''
     $('retest3').textContent=''
   }else{
     $('price3').textContent='Giá sàn '+pct(q[10],3)+' · RAROC tại 9,50% là '+pct(q[9])+' · '+(q[9]>=.15?'Đạt':'Chưa đạt')+' mục tiêu 15%.'
     table('bridge3',['Khoản vay 13 tuần','Giá trị'],[
       ['PD năm / 13 tuần',pct(q[0])+' / '+pct(q[1],4)],['EAD',fmt(q[2])],['Trần tài sản',fmt(q[3])],
       ['Thu hồi chiết khấu sau giới hạn',fmt(q[4])],['LGD',pct(q[5])],['Tổn thất kỳ vọng',fmt(q[6],3)],
       ['Vốn phân bổ',fmt(q[7])],['Chi phí vốn huy động',fmt(q[15],3)],['Chi phí vận hành',fmt(q[16],3)],
       ['Phí cam kết',fmt(q[17],3)],['Thu nhập sau EL trước thuế',fmt(q[8],3)]])
     $('retest3').textContent='Rút đủ tại '+pct(q[11])+'. DSCR '+fmt(q[12],3)+'×, đáy tiền '+fmt(q[13])+' tỷ, thiếu từ lô '+fmt(q[14],3)+' tỷ. '+(q[3]>=+line?'Đủ':'Thiếu')+' bảo đảm theo giả định. '+(q[12]>=1.25&&q[13]>=2200&&!q[14]?'Đạt':'Chưa đạt')+' đệm dòng tiền. Được rút 0 tỷ.'
   }
   const events=watch[key]
   $('status3').textContent=['Stop','Review','Clear','Missing','NA'].map(t=>status[t]+' '+events.filter(r=>r[1]===t).length).join(' · ')
   $('events3').innerHTML=events.map(([v,s],i)=>{
     const [owner,d,act,proof]=rules[i]
     const val=s==='NA'||v===null?'—':i===8?'Chưa đủ':[0,1,4,7].includes(i)?pct(v):i===2?fmt(v,3)+'×':fmt(v)+' tỷ'
     const detail=['Clear','NA'].includes(s)?'':'<p>'+owner+' · '+(d?d+' ngày làm việc':'Trong ngày')+' · '+act+'. Cần '+proof.toLowerCase()+'.</p>'
     return '<div class="signal '+s+'"><strong>'+metrics[i]+' · '+val+' · '+status[s]+'</strong>'+detail+'</div>'
   }).join('')
 }
 const base=$('fundCase').onchange
 function sync(fromRisk){
   for(const [a,b] of [['fundCase','case3'],['fundLine','size3']]){
     if(fromRisk)$(a).value=$(b).value
     else $(b).value=$(a).value
   }
   base()
   paint()
 }
 $('fundCase').onchange=$('fundLine').onchange=()=>sync(false)
 $('case3').onchange=$('size3').onchange=()=>sync(true)
 $('pool3').onchange=$('terms3').onchange=paint
 sync(false)
})()
