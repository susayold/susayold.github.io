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
