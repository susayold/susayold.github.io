'use strict'
;(()=>{
 const {cases,pools,checks,reasons,rows}=decisionData
 const names={DEFER:'Hoãn đề nghị',RESTRUCTURE:'Cần đổi cấu trúc',RESUBMIT:'Có thể trình lại để thẩm định'}
 function decide(scenario,line,pool,proof){
  const secured=proof.lien===true&&proof.stock===true
  const x=rows.find(r=>r.scenario===scenario&&r.line===line&&r.pool===(secured?pool:'unverified'))
  const flags=[]
  if(x.dscr<1.2)flags.push('DSCR')
  if(x.low<2000)flags.push('CASH')
  if(x.base<x.line)flags.push('BASE')
  if(x.raroc<.15)flags.push('PRICE')
  if(!Object.keys(checks).every(k=>proof[k]===true))flags.push('DOC')
  const status=flags.includes('DOC')||x.pool==='unverified'?'DEFER':flags.length?'RESTRUCTURE':'RESUBMIT'
  return {x,flags,status}
 }
 const ids=['panelCase','panelLine','panelPool']
 function refresh(){
  const proof=Object.fromEntries(Object.keys(checks).map(k=>[k,$('cp-'+k).checked]))
  const {x,flags,status}=decide($(ids[0]).value,Number($(ids[1]).value),$(ids[2]).value,proof)
  $('panelStatus').textContent=names[status]+' · Được rút 0 tỷ'
  $('panelReasons').textContent=flags.length?flags.map(k=>reasons[k]).join(' · '):'Đạt các phép thử trong kịch bản này. Cần thẩm định độc lập và quyết định mới của cấp có thẩm quyền.'
  $('panelBasis').textContent='Bảo đảm ghi nhận · '+pools[x.pool]+(x.pool!==$('panelPool').value?' vì chưa xác nhận cả quyền xử lý và kiểm kê.':'.')
  table('panelValues',['Kiểm tra','Kết quả','Điều kiện'],[
   ['DSCR',fmt(x.dscr,3)+'×','≥ 1,20×'],['Đáy tiền',fmt(x.low)+' tỷ','≥ 2.000 tỷ'],
   ['Cơ sở vay',fmt(x.base)+' tỷ','≥ '+x.line+' tỷ'],['Giá sàn',fmt(100*x.floor,3)+'%','≤ 9,50%'],
   ['RAROC',fmt(100*x.raroc)+'%','≥ 15%']])
 }
 for(const id of [...ids,...Object.keys(checks).map(k=>'cp-'+k)])$(id).onchange=refresh
 $('panelReset').onclick=()=>{
  $('panelCase').value='Base';$('panelLine').value='500';$('panelPool').value='unverified'
  for(const k of Object.keys(checks))$('cp-'+k).checked=false
  refresh()
 }
 refresh()
})()
