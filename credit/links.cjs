const {readFileSync,existsSync,readdirSync,statSync}=require('node:fs')
const vm=require('node:vm')
const assert=require('node:assert/strict')
const path=require('node:path')
const read=f=>readFileSync(f,'utf8')
const base='https://github.com/susayold/susayold.github.io/tree/main/credit/'
const cases=vm.runInNewContext(read('projects.js')+';projects')
assert.equal(cases.length,new Set(cases.map(p=>p.id)).size)
for (const [id,folder] of [['crdpi','crdpi'],['ml','home-credit']]){
 const entry=cases.find(p=>p.id===id)
 assert.equal(entry.git,base+folder)
 assert(existsSync('credit/'+folder+'/README.md'))
 const site=entry.site.split(/[?#]/)[0]
 assert(existsSync(site+'index.html'))
 let links=0
 for (const file of readdirSync(site,{recursive:true}).filter(p=>/\.(html|js)$/.test(p))){
  const body=read(site+file)
  assert.doesNotMatch(body,/github\.com\/susayold\/(financial-risk-analytics-portfolio|credit-risk-analytics-ml-scoring)\b/)
  for(const match of body.matchAll(/github\.com\/susayold\/susayold\.github\.io\/(tree|blob)\/main\/(credit\/[^"'\s<>#?)]+)/g)){
   const target=path.normalize(match[2])
   assert(target.startsWith('credit/'))
   assert(existsSync(target),target)
   assert.equal(statSync(target).isDirectory(),match[1]==='tree',target)
   links++
  }
 }
 assert(links>0)
 console.log(id,links,'public source references verified')
}
