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
const spec=[['amt','Khoản vay · tỷ',0,500,10,500],['roll','Gia hạn · %',75,100,1,95],['dio','Thêm ngày tồn kho',-2,10,.25,0],['dpo','Trả nhà cung cấp sớm · ngày',0,8,.05,0]]
$('controls').innerHTML=spec.map(([id,label,min,max,step,v])=>'<label>'+label+'<output id="v'+id+'"></output><input type="range" id="'+id+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+v+'"></label>').join('')
function calc(){
 const [loan,roll,dio,dpo]=spec.map(([id])=>{let n=+$(id).value;$('v'+id).textContent=fmt(n);return n})
 const cf=scenarios[0].cfads-.2*.095*(500-loan)-(dio+dpo)*134920.37052/365
 const due=29930.943*(.05+1-roll/100)+loan*1.095
 const room=cf-1.2*due
 $('answer').innerHTML='<b>DSCR '+fmt(cf/due,3)+'×</b> · '+(room>=0?'Dư ':'Thiếu ')+fmt(Math.abs(room))+' tỷ so với yêu cầu dòng tiền.<br>'+(loan>490?'Vượt trần tài sản đã làm tròn. ':'')+'Hồ sơ chưa đủ để rút vốn.'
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
