for(let e of document.querySelectorAll('figure')){
 let k=e.dataset.id
 e.querySelector('input').oninput=function(){
  let r=draw(k,Number(this.value));e.querySelector('.drawing').innerHTML=r.svg;e.querySelector('output').textContent=r.out
 }
}
let ids=[...document.querySelectorAll('section')]
function navmark(){
 let current=ids.filter(s=>s.getBoundingClientRect().top<160).pop()
 for(let a of document.querySelectorAll('nav a'))a.classList.toggle('now',current&&a.hash==='#'+current.id)
}
window.addEventListener('scroll',navmark,{passive:true});navmark()
const lookup=document.getElementById('lookup'),matches=document.getElementById('matches'),defNav=document.getElementById('navlist')
const lookupItems=[...document.querySelectorAll('section h1,section h2,section h3,section p.claim')].map((e,i)=>{
 const claim=e.classList.contains('claim')
 if(!e.id)e.id='entry-'+i
 let a=claim?e.querySelector('strong'):e
 let c=a.cloneNode(true);for(let el of c.querySelectorAll('.katex-mathml'))el.remove()
 let lab=c.textContent.trim()
 return [e.id,lab,lab.replace(/\s+/g,'').toLowerCase()]
})
lookup.oninput=function(){
 let val=this.value.trim().toLowerCase().replace(/\s+/g,'')
 matches.replaceChildren();defNav.hidden=!!val
 if(!val)return
 for(let [id,lab,text] of lookupItems)if(text.includes(val)){
 const a=document.createElement('a');a.textContent=lab;a.href='#'+id;matches.appendChild(a)
 }
 if(!matches.childNodes.length)matches.textContent='无匹配项'
}
let frm=document.querySelector('#finder'),bar=document.querySelector('nav')
function finderToggle(on){
 bar.classList.toggle('show',on);frm.textContent=on?'关闭':'检索';frm.setAttribute('aria-expanded',String(on))
 if(on){lookup.focus();bar.scrollTop=0}
}
frm.onclick=()=>finderToggle(!bar.classList.contains('show'))
bar.addEventListener('click',e=>{if(e.target.closest('a'))finderToggle(false)})
document.addEventListener('keydown',e=>{if(e.key==='Escape')finderToggle(false)})
const exerciseAnchors=new Map(lookupItems.filter(a=>/^(习题|解答)\d+\.\d+$/.test(a[2])).map(a=>[a[2],a[0]]))
for(let [name,id] of exerciseAnchors){
 let question=name.startsWith('习题')
 let other=exerciseAnchors.get((question?'解答':'习题')+name.slice(2))
 if(!other)throw Error('No answer '+name)
 let el=document.getElementById(id).querySelector('strong'),a=document.createElement('a')
 a.className='mate';a.href='#'+other;a.textContent=question?'查看解答':'返回习题'
 el.after(a)
}
