// Exercise every analytical selector without a browser or packages.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const read=path=>fs.readFileSync(__dirname+'/'+path,'utf8')
async function test(lab,file,en){
 const selects=[],nodes={}
 function createElement(tag){
  const e={options:[],append(){},add(opt){this.options.push(opt)},
   set value(v){this.selectedIndex=this.options.findIndex(o=>o.value===v)},innerHTML:''}
  if(tag==='select')selects.push(e)
  return e
 }
 const data=JSON.parse(read(lab+'/'+file+'.json'))
 const context={document:{documentElement:{},body:{dataset:{lab,file}},createElement,getElementById(id){return nodes[id]??=createElement(id)}},
  location:{hash:'',href:'https://example.org/'+(en?'?lang=en':'')},URL,history:{replaceState(){}},console,
  Option:class{constructor(label,value){this.value=String(value)}},
  fetch:async()=>({ok:true,json:async()=>data})}
 await vm.runInNewContext(read('lab.js'),context)
 assert.ok(selects.length)
 let count=0
 function visit(depth){
  if(depth===selects.length){
   nodes.controls.onchange()
   assert.match(nodes.result.innerHTML,/<aside>/)
   assert.doesNotMatch(nodes.result.innerHTML,/undefined|NaN|Infinity/)
   count++
   return
  }
  const s=selects[depth]
  for(const i of s.options.keys()){s.selectedIndex=i;visit(depth+1)}
 }
 visit(0)
 console.log(lab,en?'EN':'VI',count)
}
;(async()=>{
 const projects=vm.runInNewContext(read('../projects.js')+';projects')
 assert.equal(projects.filter(p=>p.id!=='ccci'&&p.id!=='fraud').length,32)
 assert.deepEqual(Array.from(projects.filter(p=>p.id==='fraud'),p=>p.git),['https://github.com/susayold/fraud-risk-analytics'])
 assert.deepEqual(Array.from(projects.filter(p=>p.id==='ccci'),p=>p.site),['corporate-credit/'])
 assert.equal(new Set(projects.map(p=>p.id)).size,projects.length)
 assert.deepEqual(Array.from(projects.filter(p=>p.site.startsWith('studies/')),p=>p.site.slice(8,-5)).sort(),Object.keys(JSON.parse(read('checks/inputs.json'))).sort())
 for(const en of [false,true])for(const [lab,file] of Object.entries({mlops:'report',advanced:'report',merchant:'merchant',capital:'reverse',policy:'pricing',checks:'inputs'}))await test(lab,file,en)
})()
