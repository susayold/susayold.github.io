const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm')
const html=fs.readFileSync(__dirname+'/index.html','utf8')
function node(){return {children:[],prepend(x){this.note=x.textContent},append(...x){this.children.push(...x)},replaceChildren(){this.children=[]},setAttribute(){}}}
const elements=Object.fromEntries([...html.matchAll(/ id="([^"]+)"/g)].map(m=>[m[1],node()]))
elements.auditData.textContent=html.split('id="auditData">')[1].split('</script>')[0]
elements.finData.textContent=html.split('id="finData">')[1].split('</script>')[0]
elements.plan.value=elements.timing.value='Base'
elements.startWeek.value=1
const data=JSON.parse(elements.auditData.textContent)
elements.firm.value='MWG'
elements.sample.value='all'
elements.basis.value='net_margin'
for(const [id,value] of Object.entries({amt:500,roll:95,dio:0,dpo:0,dso:0,access:100})){
 elements[id]={value}
 elements['v'+id]=node()
}
const document={getElementById:id=>elements[id],createElement:node}
const context={document};vm.runInNewContext(fs.readFileSync(__dirname+'/ui.js','utf8'),context)
for(const r of data.sensitivity){
 elements.sample.value=r.sample
 elements.basis.value=r.profit
 elements.sample.onchange()
 assert.ok(elements.reading.children[0].textContent.includes(r.pairs+' cặp'))
 assert.ok(elements.reading.children[3].textContent.includes(Number(r.delta).toFixed(2).replace('.',',')))
}
const firms=[...html.split('id="firm">')[1].split('</select>')[0].matchAll(/>([A-Z0-9]+)</g)]
assert.equal(firms.length,34)
for(const [,s] of firms){
 elements.firm.value=s
 elements.firm.onchange()
 assert.ok(elements.issuer.href.includes('/'+s+'/'))
 assert.ok(elements.firmdata.note.includes('Jan')===elements.firmdata.note.includes('tháng 1.'))
}
elements.roll.value=80
elements.controls.oninput()
assert.match(elements.answer.innerHTML,/0,703/)
elements.reset.onclick()
assert.match(elements.answer.innerHTML,/1,594/)
console.log('PASS 34 issuers, 6 sensitivities, DSCR stress and reset')
const cases=JSON.parse(elements.finData.textContent)
for(const [name,p] of Object.entries(cases)){
 elements.timing.value=name
 elements.timing.onchange()
 for(let i=1;i<=40;i++){
  elements.startWeek.value=i
  elements.startWeek.oninput()
  assert.equal(elements.weekTable.innerHTML.match(/<tr>/g).length,14)
 }
}
for(const [name,args] of Object.entries({Base:[95,0,0,0,100],Supplier:[95,0,3.35,0,100],Receivables:[95,0,0,3.1,100],Rollover:[80,0,0,0,100],Restricted:[95,0,0,0,25]})){
 const x=context.custom(500,...args)
 assert.ok(Math.abs(x.low-cases[name].low)<.0001)
 assert.ok(Math.abs(x.ratio-cases[name].coverage)<1e-7)
}
console.log('PASS 360 windows and 5 Python/JS scenarios')
const picks=['gradeChoice','shockChoice','limitChoice','useChoice','ccfChoice','pdChoice','poolChoice','alertChoice']
picks.forEach((key,i)=>elements[key].value=[3,2,1,2,1,1,0,0][i])
for(const script of ['risk-data.js','risk-ui.js'])vm.runInNewContext(fs.readFileSync(__dirname+'/'+script,'utf8'),context)
assert.match(elements.gradeResult.innerHTML,/Thông thường → Rà soát sâu/)
assert.match(elements.stressReading.textContent,/70 đường/)
assert.match(elements.quote.innerHTML,/9,900%/)
assert.match(elements.alertSummary.textContent,/1 điều kiện dừng/)
function choose(key,x){elements[key].value=x;elements[key].onchange()}
for(let i=0;i<216;i++){
 let n=i
 for(const [k,b] of [['poolChoice',4],['pdChoice',3],['ccfChoice',3],['useChoice',3],['limitChoice',2]]){
  elements[k].value=n%b;n=Math.floor(n/b)
 }
 elements.poolChoice.onchange()
 assert.doesNotMatch(elements.quote.innerHTML,/NaN|undefined/)
 const row=fs.readFileSync(__dirname+'/pricing.csv','utf8').split('\n')[i+1].split(',')
 assert.ok(elements.quote.innerHTML.includes((+row[18]*100).toLocaleString('vi-VN',{minimumFractionDigits:3,maximumFractionDigits:3})))
}
for(let i=0;i<9;i++){
 choose('alertChoice',i)
 assert.equal(elements.alertRows.innerHTML.match(/class="signal/g).length,7)
}
for(let i=0;i<6;i++)choose('gradeChoice',i)
for(let i=0;i<4;i++)choose('shockChoice',i)
console.log('PASS Phase 3 menus and 216 prices')
elements.panelCase.value='Base'
elements.panelPool.value='unverified'
elements.panelLine.value='500'
const cp=['entity','lien','stock','funding','review']
for(const k of cp)elements['cp-'+k].checked=false
for(const script of ['decision-data.js','decision-ui.js'])vm.runInNewContext(fs.readFileSync(__dirname+'/'+script,'utf8'),context)
assert.match(elements.panelStatus.textContent,/Hoãn/)
const matrix=fs.readFileSync(__dirname+'/committee-scenarios.csv','utf8').trim().split('\n').slice(1)
assert.equal(matrix.length,108)
for(const row of matrix){
 const parts=row.split(',')
 elements.panelCase.value=parts[0]
 elements.panelLine.value=parts[1]
 elements.panelPool.value=parts[2]
 for(let i=0;i<32;i++){
  cp.forEach((k,j)=>elements['cp-'+k].checked=!!(i&(1<<j)))
  elements.panelCase.onchange()
  const status=i<31?'DEFER':parts[12]
  assert.ok(elements.panelStatus.textContent.startsWith({DEFER:'Hoãn',RESTRUCTURE:'Cần đổi',RESUBMIT:'Có thể trình'}[status]))
  assert.match(elements.panelStatus.textContent,/Được rút 0 tỷ/)
  if((i&6)!==6)assert.ok(elements.panelBasis.textContent.includes('Chưa xác minh'))
 }
}
elements.panelReset.onclick()
assert.equal(elements.panelPool.value,'unverified')
assert.ok(cp.every(k=>!elements['cp-'+k].checked))
console.log('PASS committee 108 x 32 states and reset')
elements.firm.addEventListener=(_,fn)=>{elements.firm.review=fn}
Object.assign(elements.cohort,{value:'all'})
elements.horizon.value='both'
elements.earnings.value='net_margin'
for(const file of ['study-data.js','study.js'])vm.runInNewContext(fs.readFileSync(__dirname+'/'+file,'utf8'),context)
assert.match(elements.finding.textContent,/7,30/)
for(const [,s] of firms){
 elements.firm.value=s
 elements.firm.review()
 assert.equal(elements.reviewTable.innerHTML.split('<tr>').length,6)
}
for(const sample of ['all','dec','screened','retail'])
 for(const basis of ['net_margin','alt_margin'])
  for(const w of ['both','2024','2025','fixed']){
   elements.cohort.value=sample
   elements.earnings.value=basis
   elements.horizon.value=w
   elements.horizon.onchange()
   assert.equal(elements.scoreTable.innerHTML.split('<tr>').length,w==='fixed'?5:7)
   assert.doesNotMatch(elements.scoreTable.innerHTML,/undefined|NaN/)
  }
console.log('PASS V3 issuer register and 32 forecast selections')
elements.fundCase.value='Base'
elements.fundCase.selectedOptions=[{textContent:'Cơ sở'}]
elements.fundLine.value='500'
elements.fundWeek.value='1'
for(const file of ['funding-data.js','funding.js'])vm.runInNewContext(fs.readFileSync(__dirname+'/'+file,'utf8'),context)
assert.match(elements.fundSummary.textContent,/1,298/)
assert.match(elements.fundVerdict.textContent,/98,12%/)
assert.match(elements.answer.innerHTML,/91,12%/)
const menu=html.split('id="fundCase">')[1].split('</select>')[0]
const scenarios=[...menu.matchAll(/value="(\w+)"/g)]
assert.equal(scenarios.length,17)
for(const [,s] of scenarios)for(const size of ['0','490','500']){
 elements.fundCase.value=s
 elements.fundLine.value=size
 elements.fundLine.onchange()
 for(const id of ['fundAnnual','fundCap','fundWC','fundLot'])assert.doesNotMatch(elements[id].innerHTML,/NaN|undefined/)
 assert.match(elements.fundVerdict.textContent,/Được rút 0 tỷ/)
 for(let i=1;i<=40;i++){
   elements.fundWeek.value=i
   elements.fundWeek.oninput()
   assert.equal(elements.fundWeeks.innerHTML.match(/<tr>/g).length,14)
 }
}
console.log('PASS 51 V3 cases and 2040 moving windows')
elements.case3.selectedOptions=elements.fundCase.selectedOptions
elements.pool3.value='unverified'
elements.terms3.value='standard'
for(const file of ['credit3-data.js','credit3.js'])vm.runInNewContext(fs.readFileSync(__dirname+'/'+file,'utf8'),context)
for(const [,s] of scenarios)for(const size of ['0','490','500']){
 elements.fundCase.value=s
 elements.fundLine.value=size
 elements.fundCase.onchange()
 assert.equal(elements.case3.value,s)
 assert.equal(elements.size3.value,size)
 for(const pool of ['unverified','verified','aged','severe'])for(const terms of ['standard','stress','partial','full_ccf']){
   elements.pool3.value=pool
   elements.terms3.value=terms
   elements.terms3.onchange()
   assert.equal(elements.events3.innerHTML.match(/<strong>/g).length,9)
   assert.equal(elements.pool3.disabled,size==='0')
   if(size!=='0')assert.match(elements.retest3.textContent,/Được rút 0 tỷ/)
   for(const id of ['matrix3','drivers3','bridge3','events3'])assert.doesNotMatch(elements[id].innerHTML,/undefined|NaN/)
 }
}
elements.case3.value='Base'
elements.size3.value='490'
elements.pool3.value='verified'
elements.terms3.value='standard'
elements.case3.onchange()
assert.equal(elements.fundLine.value,'490')
assert.equal(elements.fundCase.value,'Base')
assert.match(elements.price3.textContent,/21,79/)
assert.match(elements.status3.textContent,/Dừng 1/)
console.log('PASS 544 prices and 17 no-loan views, 04–11 sync')
for(const file of ['committee3-data.js','committee3.js'])vm.runInNewContext(fs.readFileSync(__dirname+'/'+file,'utf8'),context)
const proof=Object.keys(elements).filter(x=>x.startsWith('cp')&&!x.includes('-')&&elements[x].onchange)
assert.equal(proof.length,7)
for(const row of fs.readFileSync(__dirname+'/v3-committee.csv','utf8').trim().split(/\r?\n/).slice(1)){
 const [case3,size3,pool3,terms3]=row.split(',')
 for(const [id,v] of Object.entries({case3,size3,pool3,terms3}))if(v!=='none'){
   elements['cc'+id].value=v
   elements['cc'+id].onchange()
 }
 assert.equal(elements.fundCase.value,case3)
 assert.equal(elements.fundLine.value,size3)
 assert.ok(proof.every(id=>!elements[id].checked))
 assert.ok(elements.ccresult.textContent.startsWith(size3==='0'?'Không':'Hoãn'))
 for(const id of proof)elements[id].checked=true
 elements.cpchallenge.onchange()
 assert.ok(elements.ccresult.textContent.startsWith(({RESUBMIT:'Có thể',RESTRUCTURE:'Cấu trúc',DEFER:'Hoãn',NO_REQUEST:'Không'})[row.split(',')[15]]))
 assert.doesNotMatch(elements.ccmatrix.innerHTML+elements.ccaction.textContent,/undefined|NaN/)
 assert.match(elements.ccresult.textContent,/Được rút 0 tỷ/)
}
elements.fundCase.value='Base'
elements.fundCase.onchange()
assert.equal(elements.cccase3.value,'Base')
assert.ok(proof.every(id=>!elements[id].checked))
console.log('PASS committee, 561 linked views')
