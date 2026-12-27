(() => {
 const {scores,checks,records,history}=studyData
 const names={cash:'CFO',income:'Lợi nhuận',blend:'50/50',ridge2:'Ridge 2',ridge6:'Ridge 6'}
 const status={parent_matched:'Khớp phần cổ đông mẹ',review_first:'Ưu tiên đối chiếu',review_gap:'Có chênh lệch',scope_unknown:'Chưa xác nhận phạm vi'}
 function issuerReview(){
   const s=$('firm').value
   const rows=records.filter(r=>r.symbol===s)
   table('reviewTable',['FY','Ngày chốt theo hồ sơ','LNST','Công bố BCTC'],rows.map(r=>{
     const e=checks.find(x=>x.symbol===s && x.year===r.year)
     const url=s==='MWG'?history.find(x=>x.year===r.year).source:e?.source
     return [r.year,url?'<a href="'+url+'">31/12/'+r.year+(e?.evidence==='Q4'?' · Q4':'')+' ↗</a>':'—',
       status[r.status],r.reported_on?'<a href="'+r.source+'">'+r.reported_on+' ↗</a>':'—']
   }))
 }
 function forecasts(){
   const rows=scores.filter(r=>r.sample===$('cohort').value && r.window===$('horizon').value && r.basis===$('earnings').value)
   const ref=rows[0].ref
   $('scopeText').textContent=rows[0].firms+' mã · '+rows[0].pairs+' cặp · Chênh MAE so với '+names[ref]+'. Giá trị âm nghĩa là sai số nhỏ hơn.'
   table('scoreTable',['Quy tắc','MAE','Trung vị |e|','RMSE','Bias','Δ MAE','Khoảng 95%'],rows.map(r=>[
     names[r.model],...[r.mae,r.medae,r.rmse,r.bias].map(x=>fmt(+x)),ref===r.model?'Mốc':fmt(+r.delta),
     ref===r.model?'—':fmt(+r.low)+' → '+fmt(+r.high)]))
   const best=rows.reduce((a,b)=>+a.mae<+b.mae?a:b)
   $('finding').textContent=names[best.model]+' có MAE thấp nhất trong lựa chọn này ('+fmt(+best.mae)+'). '+
     (best.model===ref?'Đây cũng là mốc so sánh.':+best.high>=0?'Khoảng chênh lệch chứa 0. Chưa đủ bằng chứng để thay mốc.':'Khoảng chênh lệch nằm dưới 0 trong mẫu này.')+
     (+best.firms<10?' Mẫu quá nhỏ để suy rộng.':'')
 }
 $('firm').addEventListener('change',issuerReview)
 for(const id of ['cohort','horizon','earnings']) $(id).onchange=forecasts
 table('longTable',['FY ↗','LNST hợp nhất','Cổ đông mẹ','NCI','CFO','CFO / DT'],history.map(r=>[
   '<a href="'+r.source+'">'+r.year+' ↗</a>',...[r.group_profit,r.parent_profit,r.nci,r.cfo].map(x=>fmt(+x/1e9,3)),fmt(100*r.cfo/r.sales)+'%']))
 issuerReview()
 forecasts()
})()
