const fs=require('fs'),path=require('path'),katex=require('katex')
const {art,draw}=require('./draw.js')
const get=f=>fs.readFileSync(f,'utf8'),put=fs.writeFileSync
const title='算术张量几何讲义'
const dir='build/'+title+'/'
const md=dir+'分章书稿/'
fs.mkdirSync(md+'图/',{recursive:true})
let nmath=0
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
function tex(t,displayMode=false){
 nmath++
 try{return katex.renderToString(t,{displayMode,throwOnError:true,strict:'error',output:'htmlAndMathml',trust:false})}
 catch(e){console.error('TeX error:',t);throw e}
}
function inline(s){
 let env=[],token=t=>'§'+(env.push(t)-1)+'§'
 let line=s.replace(/\$([^\$\n]+)\$([。？！、，）]?)/g,(_,t,p)=>token(p?'<span class="bind">'+tex(t)+p+'</span>':tex(t))).replace(/\[([^\]]+)\]\((https?:\/\/[^)]+)\)/g,(_,x,u)=>token('<a href="'+esc(u)+'">'+esc(x)+'</a>'))
 if(line.includes('$'))throw Error(s)
 line=esc(line).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/\*([^*]+)\*/g,'<i>$1</i>')
 for(let k=0;k<3;k++)line=line.replace(/§(\d+)§/g,(_,i)=>env[i])
 return line
}
function figure(id){
 const [label,lo,hi,v,note]=art[id],{svg,out}=draw(id,v)
 put(md+'图/'+id+'.svg',svg)
 return '<figure data-id="'+id+'"><div class="drawing">'+svg+'</div><div class="control"><label for="q'+id+'">'+label+'</label><input type="range" id="q'+id+'" min="'+lo+'" max="'+hi+'" value="'+v+'"><output>'+out+'</output></div><figcaption>'+note+'</figcaption></figure>'
}
function block(s){
 if(s.startsWith('$$\n')&&s.endsWith('\n$$'))return '<div class="eq">'+tex(s.slice(3,-3),true)+'</div>'
 if(s.startsWith('<!-- FIG:'))return figure(s.split(':')[1].split(' ')[0])
 if(s.startsWith('### '))return '<h3>'+inline(s.slice(4))+'</h3>'
 if(s.startsWith('## '))return '<h2>'+inline(s.slice(3))+'</h2>'
 if(s.startsWith('|')){
 let rows=s.split('\n'),row=(s,tag)=>'<tr>'+s.slice(1,-1).split('|').map((e,k)=>{
let val=inline(e.trim())
if(k===0&&tag==='td'&&rows[0].includes('章与页')){let [desc,pg]=val.split('，');val='<a href="https://doi.org/10.1007/978-3-662-57265-8_'+parseInt(desc)+'">'+desc+'</a><span class="ref">第 '+pg+' 页</span>'}
return '<'+tag+'>'+val+'</'+tag+'>'}).join('')+'</tr>'
 return '<div class="tbl"><table class="'+(rows[0].includes('章与页')?'survey':'')+'"><thead>'+row(rows[0],'th')+'</thead><tbody>'+rows.slice(2).map(r=>row(r,'td')).join('')+'</tbody></table></div>'
 }
 if(s.startsWith('- '))return s.split('\n').map(l=>'<p class="point">'+inline(l.slice(2))+'</p>').join('')
 return '<p>'+inline(s)+'</p>'
}
let idx=get('index.txt').trim().split('\n').map(line=>{let k=line.lastIndexOf(' '),no=line.slice(0,k),key=line.slice(k+1);return {key,no,num:/^\d+$/.test(no)?'第 '+no+' 章':no}})
const parts=require('./parts.json').map(([label,guide,list])=>({label,guide,names:list.split(' ').filter(n=>fs.existsSync('text/'+n+'.md'))})).filter(x=>x.names.length)
let allNames=parts.flatMap(x=>x.names),byKey=Object.fromEntries(idx.map(x=>[x.key,x]))
let sections=[]
function normalize(txt,no){
 let t=txt.replace(/\r/g,'').replace(/^\s+|\s+$/g,'')
 let ex=0
 return t.split(/\n\n+/).map(s=>{
 if(/^## 习题/.test(s))ex=1
 if(ex)s=s.replace(/^(?:\*\*(\d+)[.。]\*\*|(\d+)\.)\s+/,(t,a,b)=>'**习题 '+no+'.'+(a||b)+'。** ')
 return s
 }).join('\n\n')
}
let chapter='',secnum=0,subnum=0,fignum=0,hd=[]
for (let key of allNames){
 let {no,num}=byKey[key],i=idx.findIndex(x=>x.key===key)
 chapter=no.replace('附录 ','');secnum=0;subnum=0;fignum=0;hd=[]
 let raw=normalize(get('text/'+key+'.md'),chapter)
 let [h,...ss]=raw.split(/\n\n+/),t=h.slice(2).trim()
 if(!h.startsWith('# ')||t.includes('\n')) throw Error(key+': '+h)
 let fn=(i===0?'00a':i===1?'00b':i<=43?no.padStart(2,'0'):i<=47?chapter:'E')+'-'+t.replaceAll(' ','').replace(/[\/:?]/g,'')+'.md'
 let html='<div class="eyebrow">'+num+'</div><h1>'+inline(t)+'</h1>'
 try{
 for(let v of ss){
 let ms=v.match(/^(##|###) (.*)$/)
 if(ms){
 const level=ms[1].length,short=ms[2]
 if(level===2){secnum++;subnum=0}else subnum++
 const prefix=chapter+'.'+secnum+(level===2?'':'.'+subnum),label=/^\d+|^[ABCD]/.test(prefix)?prefix+'　':''
 const anchor='s-'+key+'-'+secnum+'-'+subnum
 let head=label+short
 html+='<h'+level+' id="'+anchor+'">'+(label?'<span class="sn">'+label+'</span>':'')+inline(short)+'</h'+level+'>'
 hd.push({anchor,head,level})
 } else if(v.startsWith('<!-- FIG:')){
 html+=block(v).replace('<figcaption>','<figcaption><b>图 '+chapter+'.'+(++fignum)+'</b>　')
 } else if(/^\*\*(引用定理|引用命题|手稿输入|手稿定理|构造|定理|命题|引理|推论|定义|例|反例|习题|解答) (?:[0-9]+|[ABCD])\.\d+(?:（|\*)/.test(v)){
 html+=block(v).replace('<p>','<p class="claim">')
 } else if(/^\d+\. /.test(v))html+=v.split(/\n(?=\d+\. )/g).map(q=>'<p class="ord">'+inline(q)+'</p>').join('')
 else html+=block(v)
 }
 }catch(e){console.error('Chapter error',key);throw e}
 raw=raw.replace(h,'# '+num+'　'+t)
 let jh=0,jf=0
 raw=raw.replace(/^(##+ )(.*)$/gm,(_,pr,t)=>pr+hd[jh++].head)
 put(md+fn,raw.replace(/<!-- FIG:(\w+) -->/g,(_,id)=>'![图 '+chapter+'.'+(++jf)+'　'+art[id][4]+'](图/'+id+'.svg)')+'\n')
 sections.push({i,name:key,t,fn,num,html,hd})
}
const filename=title+'-交互版.html'
for(let z of sections){
let k=0
if(['reading','compass'].includes(z.name))z.html=z.html.replaceAll('<table class="">',()=>'<table class="'+z.name+(++k)+'">')
}
let chapters=sections.map((z,j)=>'<section id="'+z.name+'">'+z.html+'<div class="jump"><a href="#toc">目录</a>'+(sections[j+1]?'<a href="#'+sections[j+1].name+'">'+sections[j+1].num+'　→</a>':'')+'</div></section>').join('')
const linkline=z=>'<a class="line" href="#'+z.name+'"><small>'+z.num+'</small>'+z.t+'<span></span><b>↗</b></a>'
let toc='<div id="toc" class="toc">'+parts.map((p,i)=>'<div class="spread" data-i="'+i+'"><div class="eyebrow">目录　/　'+String(i+1).padStart(2,'0')+'</div><h1>'+p.label+'</h1>'+p.names.map(n=>linkline(sections.find(s=>s.name===n))).join('')+'<p>'+p.guide+'</p></div>').join('')+'</div>'
let nav='<nav><h4><a href="#front">'+title+'</a></h4><input type="search" id="lookup" aria-label="查找章、节和命题" placeholder="查找章、节和命题"><div id="matches"></div><div id="navlist">'+parts.map(p=>'<div class="navtitle">'+p.label+'</div>'+p.names.map(n=>{let z=sections.find(s=>s.name===n);return '<a href="#'+z.name+'"><b>'+z.num+'</b>'+z.t+'</a>'}).join('')).join('')+'</div></nav>'
function hero(){
 const proj=(i,j,k)=>[316+48*(i-j),240+23*(i+j)-51*k]
 let all=''
 for (let k=-2;k<=2;k++)for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){
 let u=[i,j,k], [x,y]=proj(...u)
 for(let r of [0,1,2])if(u[r]<2){
 let v=[...u];v[r]++
 const [a,b]=proj(...v), hot=(r===2&&i===2&&j===-2)||(r===1&&i===2&&k===2)||(r===0&&j===2&&k===2)
 all+='<path d="M'+x+' '+y+'L'+a+' '+b+'" stroke="'+(hot?'#ffad66':'#c1ddfc')+'" stroke-width="'+(hot?3:1.2)+'" opacity="'+(hot?1:0.56)+'"/>'
 }
 all+='<circle cx="'+x+'" cy="'+y+'" r="'+(k===2?2.6:1.9)+'" fill="'+(k===2?'#f1c190':'#d7e3fa')+'"/>'
 }
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 632 477" aria-label="三维格点盒的平行投影">'+all+'</svg>'
}
let cover='<div id="front" class="cover"><div class="kicker">TENSOR GEOMETRY　 /　 LECTURE NOTES</div><h1>'+title+'</h1><div class="strap">从有限关系、谱点到互反律</div>'+hero()+'<div class="base"><span>算术与几何</span><span>数学研究讲义　·　修订本</span></div></div>'
let kd=path.dirname(require.resolve('katex'))+'/'
let css=get(kd+'katex.min.css').replace(/src:url\(fonts\/(.*?\.woff2)\)[^;}]+/g,(_,f)=>'src:url(data:font/woff2;base64,'+fs.readFileSync(kd+'fonts/'+f).toString('base64')+') format("woff2")')+'\n'+get('book.css')
let inter=get('draw.js')+'\n'+get('interactive.js')
let html='<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'</title><!-- '+get(kd+'../LICENSE')+' --><style>'+css+'</style></head><body>'+nav+'<main><div class="book">'+cover+toc+chapters+'</div></main><button id="finder" type="button" aria-controls="lookup" aria-expanded="false">检索</button><a id="back" href="#toc">目录 ↑</a><script>'+inter+'</script></body></html>'
put(dir+filename,html)
put('order.json',JSON.stringify(sections.map(({html,...v})=>v),null,2))
