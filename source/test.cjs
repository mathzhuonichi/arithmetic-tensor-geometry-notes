const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{chromium}=require('playwright-core'),assert=require('assert')
async function run(){
 fs.mkdirSync("qa",{recursive:true})
 const b=await chromium.launch({executablePath:require('./browser.cjs'),headless:true})
 const t='算术张量几何讲义',d=path.resolve('build',t)
 const pg=fs=>pathToFileURL(fs).href
 const mobile=390
 try{
 const p=await b.newPage({viewport:{width:1350,height:870}})
 await p.context().setOffline(true)
 const errors=[]
 p.on('pageerror',e=>errors.push(e.toString()))
 p.on('request',r=>{if(r.url().startsWith('http'))errors.push(r.url())})
 await p.goto(pg(path.resolve('build',t,'本地原文对读.html')))
 for(let [x,n] of [['直接',8],['背景',15],['相关',22],['全部',45]]){
  await p.getByRole('button',{name:x,exact:true}).click()
  assert.equal(await p.locator('#topics tbody tr:visible').count(),n)
 }
 await p.goto(pg(path.join(d,'命题与证明索引.html')))
 let total=require('./layout.json').labels.length
 assert.equal(await p.locator('tbody tr').count(),total)
 let ids=await p.locator('tbody tr td:first-child a').evaluateAll(e=>e.map(x=>x.hash.slice(1)))
 await p.locator('input').fill('双误差估计')
 assert(await p.locator('tbody tr:visible').count()>0)
 await p.locator('input').fill('定理6.3')
 assert((await p.locator('tbody tr:visible').count())>=1)
 await p.screenshot({path:'qa/index.png'})
 await p.locator('tbody tr:visible td:first-child a').first().click()
 await p.waitForFunction(()=>location.hash&&!!document.querySelector(location.hash))
 await p.evaluate(()=>document.fonts.ready)
 console.log('target',await p.locator(':target strong').first().textContent())
 assert((await p.locator(':target strong').first().textContent()).includes('定理 6.3'))
 let vertical=await p.evaluate(()=>document.querySelector(':target').getBoundingClientRect().top)
 console.log('target position',vertical)
 await p.screenshot({path:'qa/theorem.png'})
 const tests=await p.evaluate((ids)=>{
 let count=0
 for(let e of document.querySelectorAll('figure')){
  let r=e.querySelector('input')
  for(let i=+r.min;i<=+r.max;i++){
   r.value=i;r.dispatchEvent(new Event('input'))
   if(/NaN|undefined|Infinity/.test(e.querySelector('svg').outerHTML))throw Error(e.dataset.id)
   count++
  }
 }
 for(let id of ids)if(!document.getElementById(id))throw Error(id)
 for(let a of document.querySelectorAll('.mate'))if(document.querySelector(a.hash+' .mate').hash!=='#'+a.closest('p').id)throw Error(a.hash)
 return [count,document.querySelectorAll('.katex').length,document.querySelectorAll('.survey tbody tr').length,document.querySelectorAll('.toc .line').length,document.fonts.check('17px KaTeX_Main'),document.querySelectorAll('.mate').length]
 },ids)
 console.log('offline, all sliders, formulas, source chapters, sections, math fonts, exercise links',tests)
 assert.deepEqual(tests.slice(1),[require('./layout.json').equations,45,49,true,176])
 await p.locator('#lookup').fill('习题 6.1')
 await p.locator('#matches a').first().click()
 await p.locator(':target .mate').click()
 assert.equal(await p.locator(':target strong').first().textContent(),'解答 6.1')
 await p.setViewportSize({width:mobile,height:850})
 await p.locator('#finder').click()
 await p.locator('#lookup').fill('定义 3.3')
 await p.locator('#matches a').first().click()
 assert((await p.locator(':target strong').first().textContent()).includes('定义 3.3'))
 await p.waitForTimeout(500)
 await p.screenshot({path:'qa/phone.png'})
 assert((await p.evaluate(()=>document.body.scrollWidth))<=mobile)
 assert.equal(await p.locator('nav:visible').count(),0)
 await p.locator('#back').click();assert(p.url().endsWith('#toc'))
 assert.deepEqual(errors,[])
 console.log('OK, no remote requests and all index entries present')
 } finally {await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
