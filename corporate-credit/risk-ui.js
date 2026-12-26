'use strict'
;(()=>{
 const {grades,stress,prices,watch,rules}=creditRisk
 const val=id=>Number($(id).value)
 const pct=(x,d=2)=>fmt(100*x,d)+'%'
 const bands={Routine:'Thông thường',Watch:'Tăng giám sát',Review:'Rà soát sâu'}
 table('gradeHistory',['Năm','Đòn bẩy','Bao phủ','Chuyển đổi','Biên FCF','Điểm','Nhóm'],
 grades.slice(0,4).map(g=>[g.period,fmt(g.leverage),fmt(g.cover),fmt(g.conversion),fmt(g.fcf_pct)+'%',g.score,bands[g.band]]))
 function grade(){
  const g=grades[val('gradeChoice')+4]
  $('gradeResult').innerHTML='<strong>'+g.score+'/8 · '+bands[g.raw]+(g.raw===g.band?'':' → '+bands[g.band])+'</strong><p>Đòn bẩy '+fmt(g.leverage)+'× ('+g.debt_pts+' điểm) · Bao phủ '+fmt(g.cover)+'× ('+g.interest_pts+') · Chuyển đổi '+fmt(g.conversion)+'× ('+g.cash_pts+') · Biên FCF '+fmt(g.fcf_pct)+'% ('+g.fcf_pts+').</p>'+(g.reason==='debt service/liquidity'?'Chạm điều kiện rà soát bắt buộc về trả nợ hoặc thanh khoản.':'Phân nhóm theo điểm. Cần kiểm tra riêng hồ sơ rút vốn.')
 }
 function simulate(){
  const i=val('shockChoice')*4,rows=stress.slice(i,i+4),x=rows[3]
  $('stressBars').innerHTML='<strong>Tỷ lệ DSCR dưới 1,20×</strong>'+rows.map(r=>'<div class="auditRow"><span>'+r.line+' tỷ</span><meter aria-label="Tỷ lệ dưới sàn tại '+r.line+' tỷ" max="1" value="'+r.below_target+'"></meter><span>'+pct(r.below_target)+'</span></div>').join('')
  $('stressReading').textContent='Tại 500 tỷ, '+fmt(x.missed*x.n,0)+' đường thiếu tiền trong năm nhưng không thiếu cuối năm. Giảm xuống 490 tỷ làm tỷ lệ dưới sàn giảm '+fmt(rows[2].paired_delta*100,3)+' điểm phần trăm. Sai số chuẩn của chênh lệch là '+fmt(rows[2].paired_se*100,3)+' điểm.'
  table('riskGrid',['Vay · tỷ','DSCR P5','Dưới 1×','Thiếu theo tuần','Thiếu cuối năm','Đuôi 5% · tỷ'],rows.map(r=>[r.line,fmt(r.p05,3),pct(r.below_one),pct(r.weekly_gap),pct(r.year_gap),fmt(r.tail_mean)]))
 }
 const keys=['limitChoice','useChoice','ccfChoice','pdChoice','poolChoice']
 function price(){
  const [a,b,c,d,e]=keys.map(val)
  const i=(((a*3+b)*3+c)*3+d)*4+e
  const [ead,base,lgd,el,raroc,floor,profit,dscr,recovery]=prices[i]
  const line=[490,500][a],drawn=line*[.6,.8,1][b]
  const bp=(.095-floor)*10000
  $('quote').innerHTML='<strong>Giá sàn '+pct(floor,3)+' · RAROC '+pct(raroc)+'</strong><p>Ở lãi suất 9,50%, '+(bp>=0?'dư ':'thiếu ')+fmt(Math.abs(bp),1)+' điểm cơ bản so với giá sàn. Lợi nhuận sau yêu cầu vốn là '+fmt(profit)+' tỷ.</p><p>Cơ sở vay '+fmt(base)+' tỷ · '+(base>=line?'Đạt giới hạn tài sản.':'Không đủ bảo đảm cho hạn mức.')+' DSCR nếu rút đủ ở giá sàn '+fmt(dscr,3)+'×. Mức rút được phép vẫn bằng 0.</p>'
  table('costBridge',['Cấu phần','Giá trị'],[['Dư đã rút',drawn],['EAD',ead],['Thu hồi ghi nhận',recovery],['LGD',pct(lgd)],['Tổn thất kỳ vọng',el],['Chi phí vốn huy động',.065*drawn],['Chi phí vận hành',.007*line],['Phí cam kết thu được',.003*(line-drawn)],['Vốn kinh tế giả định',.10*ead],['Lợi nhuận yêu cầu (15% vốn)',.015*ead]].map(([k,v])=>[k,typeof v==='number'?fmt(v)+' tỷ':v]))
 }
 function monitor(){
  const i=val('alertChoice')*7,rows=watch.slice(i,i+7)
  const names=['CFO / lợi nhuận','CFO / doanh thu','Tăng tồn kho','DSCR','Đáy tiền','Tái cấp đúng hạn','Hồ sơ đầy đủ']
  const unit=(v,j)=>[1,2,5].includes(j)?pct(v):j===4?fmt(v)+' tỷ':j===6?(v?'Đủ':'Thiếu'):fmt(v,3)+'×'
  const count=s=>rows.filter(r=>r[1]===s).length
  $('alertSummary').textContent=count('Stop')+' điều kiện dừng · '+count('Review')+' cảnh báo cần rà soát · '+count('Clear')+' chỉ tiêu trong ngưỡng.'
  $('alertRows').innerHTML=rows.map(([v,status],j)=>{
   const [,op,t,owner,days,action,close]=rules[j]
   const hit=status!=='Clear'
   const state={Stop:'Dừng',Review:'Rà soát',Clear:'Trong ngưỡng',Missing:'Thiếu dữ liệu'}[status]
   return '<div class="signal '+status+'"><strong>'+state+' · '+names[j]+' · '+unit(v,j)+'</strong><br>'+(j<3?'Quan sát':'Giả định')+' · '+(j===6?'Cần đủ bốn xác nhận':'Kích hoạt khi '+(op==='lt'?'dưới ':'trên ')+unit(t,j))+(hit?'<p>'+owner+' · '+(days?'Trong '+days+' ngày':'Trong ngày')+' · '+action+'.<br>Để đóng cảnh báo cần '+close.toLowerCase()+'.</p>':'')+'</div>'
  }).join('')
 }
 for(const [id,fn] of [['gradeChoice',grade],['shockChoice',simulate],['alertChoice',monitor],...keys.map(k=>[k,price])]) $(id).onchange=fn
 grade();simulate();price();monitor()
})()
