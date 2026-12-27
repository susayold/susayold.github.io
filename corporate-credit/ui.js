const $=s=>document.getElementById(s),fmt=(v,n=2)=>v.toLocaleString('vi-VN',{minimumFractionDigits:n,maximumFractionDigits:n})
const audit=JSON.parse($("auditData").textContent)
function peer(){
 const s=$('firm').value
 $('firmdata').innerHTML='<p><a href="https://stockanalysis.com/quote/hose/'+s+'/financials/">Tổng quan tài chính '+s+' ↗</a></p>'
 $('issuer').href='https://stockanalysis.com/quote/hose/'+s+'/financials/cash-flow-statement/'
 const row=audit.periods.find(r=>r.symbol===s)
 const note=document.createElement("p")
 note.textContent=[2022,2023,2024,2025].map(y=>row["FY "+y]).join(" · ")+(row.status==="dec"?" — Đủ bốn nhãn tháng 12.":" — Có nhãn tháng 1. Chỉ giữ trong mẫu rộng khi so theo kỳ.")
 $("firmdata").prepend(note)
}
$('firm').onchange=peer;peer()
const plans=JSON.parse($('finData').textContent)
function table(id,headers,rows){
 $(id).innerHTML='<table><thead><tr>'+headers.map(h=>'<th scope="col">'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((v,i)=>i?'<td>'+v+'</td>':'<th scope="row">'+v+'</th>').join('')+'</tr>').join('')+'</tbody></table>'
}
function annual(){
 const data=plans[$('plan').value].annual
 const a=data[0]
 $('bridge').textContent='CFADS 2026F = '+fmt(a[6])+' CFO + '+fmt(a[2])+' lãi + 500 tiền mua lô riêng − '+fmt(-a[7])+' CapEx = '+fmt(a[18])+' tỷ.'
 const labels=['Doanh thu','EBIT','Lãi tiền mặt','Thuế','Lãi sau thuế','Tăng vốn lưu động thường','CFO','CFI','CFF','Tiền cuối năm','Tài sản','Nợ phải trả','Vốn chủ','Lệch cân đối','Nợ cũ đến hạn','Tái cấp','Gốc ròng kể cả khoản mới','Nợ vay cuối kỳ','CFADS','Nghĩa vụ ròng','DSCR (×)']
 table('annualTable',['Chỉ tiêu','2026F','2027F','2028F'],labels.map((label,i)=>[label,...data.map(row=>fmt(row[i],i===13||i===20?3:2))]))
}
function weeks(){
 const p=plans[$('timing').value],start=+$('startWeek').value
 const rows=p.weekly.slice(start-1,start+12)
 $('windowText').textContent=start+' – '+(start+12)
 const values=[rows[0][0],...rows.map(r=>r[11])]
 const low=Math.min(...values)
 $('lowPoint').textContent='Đáy trong cửa sổ '+fmt(low)+' tỷ · Thiếu '+fmt(Math.max(0,2000-low))+' tỷ. Đáy cả năm '+fmt(p.low)+' tỷ '+(p.week?'ở cuối tuần '+p.week:'lúc mở kỳ')+'.'
 const min=Math.min(0,...values),max=Math.max(2600,...values)
 const y=v=>12+106*(max-v)/(max-min)
 const points=values.map((v,i)=>(12+i*34)+','+y(v)).join(' ')
 $('weekChart').innerHTML='<svg viewBox="0 0 470 142" role="img" aria-label="Số dư theo tuần, nét đứt là sàn 2.000 tỷ"><path d="M12 '+y(2000)+' H454" stroke="#a74619" stroke-dasharray="5 3"/><polyline points="'+points+'" fill="none" stroke="#00665d" stroke-width="3"/>'+values.map((v,i)=>'<circle cx="'+(12+i*34)+'" cy="'+y(v)+'" r="4" fill="'+(v<2000?'#a74619':'#00665d')+'"><title>'+fmt(v)+' tỷ</title></circle>').join('')+'<text x="6" y="138">Đầu kỳ</text><text x="170" y="138">– – Sàn 2.000 tỷ</text><text x="399" y="138">T'+(start+12)+'</text></svg>'
 table('weekTable',['Tuần','Mở kỳ','Thu','Chi','Nợ ròng','Cuối kỳ'],rows.map((r,i)=>[start+i,...[r[0],r[1],r[2]+r[3]+r[4]+r[5],r[6]+r[9]-r[10],r[11]].map(v=>fmt(v,1))]))
}
$('plan').onchange=annual
$('startWeek').oninput=weeks
$('timing').onchange=()=>{
 $('startWeek').value=Math.max(1,Math.min(40,plans[$('timing').value].week-6))
 weeks()
}
annual();weeks()
table('limitTable',['Kịch bản','DSCR','Thiếu so sàn','Trần dòng tiền','Trần kỹ thuật'],Object.values(plans).map(p=>[p.label,fmt(p.coverage,3),fmt(p.gap),fmt(p.cash_cap),fmt(p.conditional,0)]))
const spec=[['amt','Khoản vay · tỷ',0,500,10,500],['roll','Gia hạn đúng hạn · %',75,100,1,95],['dio','Thêm ngày tồn kho',-2,10,.25,0],['dpo','Trả nhà cung cấp sớm · ngày',0,8,.05,0],['dso','Thu tiền chậm · ngày',0,6,.1,0],['access','Tiền đầu kỳ sử dụng được · %',0,100,5,100]]
$('controls').innerHTML=spec.map(([id,label,min,max,step,v])=>'<label>'+label+'<output id="v'+id+'"></output><input type="range" id="'+id+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+v+'"></label>').join('')
function custom(loan,roll,dio,dpo,dso,access){
 const wc=((dio+dpo)*134920.37052+dso*168402.39768)/365
 const interest=(loan-500)*.095
 const cf=plans.Base.cfads+.2*interest-wc
 const due=29930.943*(1.05-roll/100)+loan*1.095
 const locked=4999.926*(1-access/100)
 let low=4999.926-locked,month=0
 plans.Base.weekly.forEach((r,i)=>{
  if(r[6]>0)month++
  const w=i+1
  const cash=r[11]-locked-wc*w/52-interest*month/12+.2*interest*Math.floor(w/13)/4-(w===52?loan-500+29930.943*(.95-roll/100):0)
  low=Math.min(low,cash)
 })
 return {ratio:cf/due,room:cf-1.2*due,low,cf,due}
}
function calc(){
 const [loan,...inputs]=spec.map(([id])=>{const n=+$(id).value;$('v'+id).textContent=fmt(n);return n})
 const x=custom(loan,...inputs)
 let cap=0
 for(let a=10;a<=Math.min(490,loan);a+=10){
  const test=custom(a,...inputs)
  if(test.room>=0&&test.low>=2000)cap=a
 }
 const required=100*(1.05-(x.cf/1.2-loan*1.095)/29930.943)
 $('answer').innerHTML='<b>DSCR '+fmt(x.ratio,3)+'×</b> · '+(x.room>=0?'Dư ':'Thiếu ')+fmt(Math.abs(x.room))+' tỷ so với yêu cầu dòng tiền.<br>CFADS '+fmt(x.cf)+' · Nghĩa vụ '+fmt(x.due)+' · Đáy tiền '+fmt(x.low)+' tỷ.<br>'+(required>100?'Gia hạn 100% vẫn thiếu.':'Gia hạn tối thiểu theo DSCR '+fmt(Math.ceil(required*100)/100)+'%.')+'<br>Trần kỹ thuật trong đề nghị <b>'+fmt(cap,0)+' tỷ</b>. Đủ điều kiện rút 0 tỷ.'
}
$('controls').oninput=calc;$('reset').onclick=()=>{spec.forEach(([id,,,,,v])=>$(id).value=v);calc()};calc()
function sensitivity(){
 const r=audit.sensitivity.find(x=>x.sample===$('sample').value && x.profit===$('basis').value)
 const out=$('reading')
 out.replaceChildren()
 const title=document.createElement('strong')
 title.textContent=r.firms+' doanh nghiệp · '+r.pairs+' cặp năm'
 out.append(title)
 for(const [label,key] of [['CFO','mae_cfo'],['Lợi nhuận','mae_profit']]){
   const line=document.createElement('div'),bar=document.createElement('meter')
   line.className='auditRow'
   bar.max=12
   bar.value=Number(r[key])
   bar.setAttribute('aria-label','Sai số '+label)
   line.append(label,bar,fmt(+r[key]))
   out.append(line)
 }
 const note=document.createElement('p')
 note.textContent='Chênh lệch '+fmt(+r.delta)+' điểm · Khoảng bootstrap 95% từ '+fmt(+r.low)+' đến '+fmt(+r.high)+'. '+(+r.low<=0 && +r.high>=0?'Khoảng chứa 0, chưa đủ bằng chứng chọn một chỉ báo.':'Khoảng không chứa 0.')
 out.append(note)
}
$('sample').onchange=$('basis').onchange=sensitivity
sensitivity()
