const { chromium }=require('playwright')
const assert=require('node:assert/strict')
const isCR=process.argv[2]==='crdpi'
const project=isCR?'financial-risk-analytics-portfolio':'credit-risk-analytics-ml-scoring'
const lab=isCR?'mlops':'advanced'
const root='https://susayold.github.io/'
async function run(){
 const browser=await chromium.launch({headless:true})
 try{
  const page=await browser.newPage()
  for(const route of ['showcase/'+project+'/', 'showcase/'+project+'/'+(isCR?'monitoring/':'dashboard.html'), 'labs/'+lab+'/', 'labs/'+lab+'/?lang=en']){
   const res=await page.goto(root+route,{waitUntil:'domcontentloaded',timeout:45000})
   assert(res.ok(),route+' '+res.status())
   if(route.startsWith('labs/')){
    const first=page.locator('select').first()
    await first.waitFor({timeout:15000})
    const result=page.locator('#result')
    const before=await result.innerText()
    await first.selectOption({index:0})
    assert.notEqual(await result.innerText(),before)
    assert(await result.locator('table').count()>=2)
    assert.doesNotMatch(await result.innerText(),/NaN|undefined|Infinity/)
   }else{
    await page.waitForFunction(()=>document.body.innerText.trim().length>180,null,{timeout:15000})
    assert.notEqual(await page.locator('body').getAttribute('data-error'),'true')
    if(route.endsWith('dashboard.html')){
     assert.equal(await page.locator('img[src*="dashboard_page_"]').count(),6)
    }
   }
   console.log('PASS',route)
  }
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
