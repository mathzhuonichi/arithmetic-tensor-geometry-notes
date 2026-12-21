const fs=require('fs'),path=require('path'),{chromium}=require('playwright-core')
const names=require('./order.json'),name='算术张量几何讲义'
const target=path.resolve('build/'+name+'/'+name+'-交互版.html')
async function run(){
 const browser=await chromium.launch({executablePath:require('./browser.cjs'),headless:true,args:['--no-sandbox','--disable-gpu']})
 try{
 const p=await browser.newPage({viewport:{width:1380,height:1000}})
 const errors=[]
 p.on('pageerror',e=>errors.push(String(e)))
 p.on('request',r=>{if(r.url().startsWith('http'))errors.push(r.url())})
 await p.goto(require('node:url').pathToFileURL(target).href);await p.evaluate(()=>document.fonts.ready)
 await p.waitForTimeout(150)
 for(let w of [1380,390]){
 await p.setViewportSize({width:w,height:950})
 let a=await p.evaluate(()=>{
 const checks=[]
 for(const e of document.querySelectorAll('figure')){
 const q=e.querySelector('input'),v=q.value
 let outs=new Set
 for(let u of [q.min,q.max,v]){
 q.value=u;q.dispatchEvent(new Event('input'))
 if(/undefined|NaN|Infinity/.test(e.querySelector('svg').outerHTML))throw Error(e.dataset.id)
 outs.add(e.querySelector('output').textContent)
 }
 checks.push([e.dataset.id,outs.size>=2])
 }
 const broken=[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.querySelector(a.hash))
 return {checks,broken:broken.length,w:[document.body.scrollWidth,innerWidth],eq:document.querySelectorAll('.katex').length,extra:[...document.querySelectorAll('p, h1, h2, h3, .control')].filter(e=>e.scrollWidth-e.clientWidth>3).map(e=>e.innerText.slice(0,45))}
 })
 console.log(w,JSON.stringify(a))
 if(a.broken||a.w[0]>w||a.checks.some(c=>!c[1]))throw Error('web')
 }
 await p.setViewportSize({width:1360,height:1056})
 if(errors.length)throw Error(errors.join(','))
 await p.locator('figure[data-id=arc]').scrollIntoViewIfNeeded()
 await p.screenshot({path:'online.png'})
 let layout=await p.evaluate(async(names)=>{
 const pieces=[document.querySelector('#front'),document.querySelector('#toc'),...document.querySelectorAll('section')]
 document.body.className='print';document.body.replaceChildren()
 let data=[],problems=[],toc=[]
 const sheet=(id)=>{
 let page=document.createElement('div');page.className='sheet';if(id)page.id=id;document.body.append(page)
 return page}
 const cover=sheet();cover.append(pieces[0])
 function wrap(ch,first){
 const pg=sheet(first?'ch-'+ch.name:undefined),n=document.querySelectorAll('.sheet:not(.mock)').length
 if(first)toc.push({name:ch.name,t:ch.num+'　'+ch.t,n})
 pg.innerHTML='<header><a href="#ch-contents">算术张量几何讲义</a><span>'+ch.num+'　 /　 '+ch.t+'</span></header><div class="pagebody"></div><footer><a href="#ch-contents">目录　↗</a><b>'+String(n).padStart(2,'0')+'</b></footer>'
 return pg.querySelector('.pagebody')
 }
 const frontPages=[...pieces[1].querySelectorAll('.spread')]
 for(const [i,pg] of frontPages.entries()){
 let dest=wrap({name:i===0?'contents':'contents'+i,t:'目录',num:'卷首'},true)
 pg.classList.add('toc')
 dest.append(pg)
 }
 const frontCount=frontPages.length
 let test=sheet();test.className='sheet mock';test.innerHTML='<div class="pagebody"></div>'
 let demo=test.firstChild
 for(let piece of pieces.slice(2))for(let e of [...piece.children])if(!e.classList.contains('jump'))demo.append(e.cloneNode(true))
 await document.fonts.ready
 for(let m of document.querySelectorAll('.mate'))m.remove()
 const nodes=[...demo.children]
 for(let el of demo.querySelectorAll('.eq')){
  let w=el.firstElementChild.scrollWidth
  if(w>el.clientWidth-6)el.style.fontSize=(.987*(el.clientWidth-6)/w)+'em'
 }
 for(let el of demo.querySelectorAll('.tbl')){
  let test=el.querySelector('table'),sz=parseFloat(getComputedStyle(test).fontSize)
  for(let i=0;i<8&&(el.getBoundingClientRect().height>824||[...test.querySelectorAll('td,th')].some(t=>t.scrollWidth>t.clientWidth+1));i++)
    test.style.fontSize=(sz-=.4)+'px'
 }
 await document.fonts.ready
 const cut=(cnt)=>{
  let pool=nodes.splice(0,cnt),max=846
  const hh=pool.map(e=>e.getBoundingClientRect().height)
  let cost=[0],prev=[],sz=pool.length
  for(let i=1;i<=sz;i++){
    let d=0;cost[i]=Infinity
    for(let j=i-1;j>=0;j--){
      d+=hh[j];if(d>max&&j<i-1)break
      if([1].includes(j))continue
      let e=pool[i-1],f=pool[i],g=pool[j],end=i===sz
      let penalty=end?.47:1
      let v=cost[j]+penalty*(1-d/max)**2
      if(!end){
       if(e.matches('h1,h2,h3,.eyebrow'))continue
       if(e.matches('.claim')&&e.innerText.length<55)v+=.23
       if(f.matches('.eq,.tbl'))v+=.27
       if(e.matches('p')&&/[，、为得有是式和于到出]$/.test(e.innerText.trim()))v+=.14
       if(f.matches('h2,h3'))v-=.026
       if(f.matches('figure'))v+=.035
      }
      if(end&&d<220&&j>0)v+=.28
      if(v<cost[i]){prev[i]=j;cost[i]=v}
    }
  }
  let arr=[]
  for(let j=sz;j>0;j=prev[j]){
   if(prev[j]===undefined)throw Error('too high '+j+': '+hh)
   arr.unshift(pool.slice(prev[j],j))
  }return arr
 }
 for(let i=0;i<names.length;i++){
 const z=names[i],all=cut(pieces[i+2].children.length-1)
 for(let j=0;j<all.length;j++){
  let container=wrap(z,j===0)
  for(let e of all[j])container.append(e)
  data.push({name:z.name,n:document.querySelectorAll('.sheet').length-1,h:Math.round(container.offsetHeight),first:container.firstChild.innerText.slice(0,22)})
 }
 }
 test.remove()
 const headings={},labels=[]
 for(let [i,sheet] of [...document.querySelectorAll('.sheet')].entries()){
  for(let v of sheet.querySelectorAll('.claim strong:first-child'))labels.push([i+1,v.innerText.trim(),v.closest('p').id]);for(let node of sheet.querySelectorAll('h2,h3')){
    const key=node.id
    if(headings[key]!==undefined)throw Error('duplicate heading '+key)
    headings[key]=i+1
  }
 }
 const roadmap={}
 for(let a of document.querySelectorAll('a.handcalc')){
  const h=document.querySelector(a.hash)
  const n=headings[h.textContent.trim()]
  if(!n)throw Error('no heading for '+a.hash)
  roadmap[a.hash.slice(4)]=n
  a.textContent=String(n)
 }
 for(let a of document.querySelectorAll('.toc a.line')){
 let ref=toc.find(r=>'#'+r.name===a.hash);a.href='#ch-'+ref.name;a.querySelector('b').textContent=String(ref.n).padStart(2,'0')
 }
 for(let q of document.querySelectorAll('.pagebody')){
 if(q.offsetHeight>852)problems.push(['height',q.closest('.sheet').querySelector('footer b').textContent,q.offsetHeight,q.children[0].innerText.slice(0,30)])
 for(let e of q.querySelectorAll('p,.eq,.tbl,td,th,h1,h2,h3,figcaption')){
 if(e.scrollWidth>e.clientWidth+3)problems.push(['width',q.closest('.sheet').querySelector('footer b').textContent,e.scrollWidth-e.clientWidth,e.innerText.slice(0,30)])
 }
 }
 return {headings,labels,roadmap,frontCount,toc,data,problems,equations:document.querySelectorAll('.katex').length,pages:document.querySelectorAll('.sheet').length}
 },names)
 console.log(JSON.stringify(layout.toc),layout.pages,'problems',layout.problems,'eq',layout.equations)
 console.log('short',layout.data.filter(z=>z.h<550))
 fs.writeFileSync('layout.json',JSON.stringify(layout,null,2))
 await p.pdf({path:'printed.pdf',preferCSSPageSize:true,printBackground:true,tagged:true,outline:false})
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
