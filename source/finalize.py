from pathlib import Path
from urllib.parse import unquote,quote
from collections import Counter
import hashlib,sys,subprocess,re,html,json,zipfile,shutil
from lxml import html as ht
import pymupdf as pdf
import pikepdf
title='算术张量几何讲义'
dest=Path('build')/title
path=dest/(title+'.pdf')
web=dest/(title+'-交互版.html')
src=dest/'分章书稿'
layout=json.load(open('layout.json'))
order=json.load(open('order.json'))
d=pdf.open('printed.pdf')
def ok(q,*x):
 if not q:raise ValueError(x)
def clean(s):return re.sub('[\\s\u200b\u3000\\xad]','',s)
def han(s):return ''.join(re.findall('[一-鿿]',s))
ok(len(d)==layout['pages'] and not layout['problems'],len(d),layout['problems'])
ok(len(order)==len(layout['toc'])-layout['frontCount']==49 and len(list(src.glob('*.md')))==49,'order')
ok(len(list((src/'图').glob('*.svg')))==22,'figs')
t=web.read_text()
ok(t.count('class="katex"')==layout['equations'],'equation number')
ok('class="katex-error"' not in t and t.count('<figure ')==22,'eq')
ptext=[p.get_text() for p in d]
for n,tt in enumerate(ptext,1):
 if n>1:ok(tt.rstrip().endswith(str(n).zfill(2)),n,'page number')
 ok(not any(w in tt for w in ['�','undefined','NaN','<!-- FIG','$$','\\begin{','\\frac{','\\log','\\Delta']),n,'unrendered')
 ok(len(han(tt))>12,'empty',n)
pages=[clean(x) for x in ptext]
cn=[han(x) for x in pages]
chmap={z['name']:z['n'] for z in layout['toc']}
items=layout['toc'][layout['frontCount']:]
marks=[[1,title,1],[1,'目录',2]]
sections=re.findall('<section id="(.*?)">(.*?)</section>',t,re.S)
ok(len(sections)==49,len(sections))
labels=layout['labels']
print('PDF',len(d),'pages,',layout['equations'],'math expressions,',len(labels),'labels')
allanchors=[]
names=set()
errors=[]
nb=0
for i,(key,part) in enumerate(sections):
 info=order[i]
 start=chmap[key]
 end=items[i+1]['n'] if i+1<len(items) else len(d)+1
 z=items[i]
 ok(key==info['name'] and clean(info['t']) in pages[start-1],key,start,'heading')
 ok(clean(z['t'])+str(start).zfill(2) in ''.join(pages[1:layout['frontCount']+1]),z)
 marks.append([1,z['t'],start])
 txt=''.join(cn[start-1:end-1])
 # Remove rendered formulas for the paragraph comparison. Retain annotation texts in the HTML book.
 part=re.sub(r'<span class="katex-mathml">.*?</math></span>','',part,flags=re.S)
 sec=ht.fragment_fromstring(part,create_parent=True)
 for c in sec.xpath('.//span[@class="katex"]|.//div[@class="jump"]|.//div[@class="control"]'):
  if c.get('class')=='katex':
   v=han(c.text_content())
   if v and v not in txt: errors.append(('math',key,v[:55]))
  c.drop_tree()
 for e in sec.xpath('.//p|.//td|.//th|.//h1|.//h2|.//h3|.//figcaption'):
  v=han(e.text_content())
  nb+=1
  if len(v)>1 and v not in txt:
   for k in range(0,len(v),9):
    if v[k:k+9] not in txt:errors.append(('prose',key,v[k:k+9],v[:45]))
 secname=info['t']
 level=1
 for e in sec.xpath('.//h2|.//h3|.//p[@class="claim"]'):
  if e.tag in ('h2','h3'):
   ttl=e.text_content().strip()
   secname=ttl
   n=layout['headings'][e.get('id')]
   ok(start<=n<end and clean(ttl) in pages[n-1],key,ttl,n)
   level=int(e.tag[-1])
   marks.append([level,ttl,n])
  else:
   ttl=e.xpath('./strong')[0].text_content().strip()
   n,cap,anchor=labels[len(allanchors)]
   keyno=re.match(r'^\S+ ([0-9A-D]+\.\d+)',ttl)
   ok(ttl==cap and start<=n<end and clean(ttl) in pages[n-1],n,ttl,cap,anchor)
   ok(ttl not in names and keyno is not None,ttl)
   names.add(ttl)
   marks.append([level+1,ttl,n])
   allanchors.append((n,cap,anchor,secname,info['num'],info['t']))
ok(len(labels)==len(allanchors),len(allanchors))
print(nb,'headings, paragraphs, captions and cells,',len(errors),'differences',errors[:6])
ok(not errors,len(errors))
d.set_toc(marks)
d.set_metadata(dict(title=title,subject='从有限关系、谱点到互反律',keywords='张量渐近谱，欧氏张量几何，模比较，阿廷互反律',creator='Codex · KaTeX'))
d.save(path,garbage=3,deflate=True)
d.close()
with pikepdf.open(path) as pd:ok(not pd.check_pdf_syntax(),'PDF structure')
d=pdf.open(path)
ok(d.get_toc()==marks,'bookmark destinations')
links=[l for p in d for l in p.get_links()]
for x in links:
 if x['kind']==2:ok(x['uri'].startswith('https://') and 'undefined' not in x['uri'],x)
 else:ok(0<=x['page']<len(d) and x['page']+1==chmap[x['nameddest'][3:]],x)
print('bookmarks',len(marks),'links',len(links))
refs=json.load(open('chap.json'))
rows=[x.strip('|').split('|') for x in (src/order[-2]['fn']).read_text().splitlines() if re.match(r'^\| \d+　',x)]
ok(len(rows)==len(refs)==45,'survey length')
for a,b in zip(rows,refs):
 ok(a[0].strip().startswith(b[0]+'　') and a[0].strip().endswith('，'+b[4]+'–'+b[5]),a)
 ok(any(l.get('uri')==b[6] for l in links),b[6])
for x in src.glob('*.md'):
 math=False
 for line in x.read_text().splitlines():
  if line=='$$':math=not math
  elif not math:
   ok(line.count('$')%2==0 and not any((j%2 and (a.strip()!=a or not a)) or (j%2==0 and j and a[0:1].isdigit()) for j,a in enumerate(line.split('$'))),x.name,line[:100])
   if line.startswith('|'):ok(not any('|' in e for e in line.split('$')[1::2]),x.name,line[:50])
 ok(not math,'math',x)
 for loc in re.findall(r'\[[^\n\]]+\]\(([^)\n]+)\)',re.sub(r'\$\$.*?\$\$|\$[^$\n]*\$','',x.read_text(),flags=re.S)):
  if not loc.startswith('https://'):ok((src/loc).exists(),x,loc)
print('cross-checked the 45 book chapters and KaTeX source delimiters')

css="""
*{box-sizing:border-box}body{margin:0 auto;max-width:1120px;padding:1.8rem 3%;background:white;color:#16314c;font:16px/1.64 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif}h1,h2{font-family:"Songti SC",STSong,serif;line-height:1.45;color:#102c49}h1{font-size:1.85rem;margin:.65rem 0}h2{font-size:1.26rem;margin:1.6rem 0 .55rem}div.type{color:#995320;font-size:.84em;letter-spacing:.13em;font-weight:560}small{font-size:.85em;color:#4f6379}a{color:#19527b;text-decoration:underline;text-decoration-thickness:.65px;text-underline-offset:.27em}td a{display:inline-block;margin:.12em .8em .12em 0}table{width:100%;border-collapse:collapse;text-align:left;font-size:.92em}td,th{padding:.65em .7em;border-bottom:1px solid #dde4eb}th{background:#e7eef8}td{vertical-align:top}tr:nth-child(even){background:#f7f9fb}input,button,select{background:#fff;border:1px solid #b8c8d9;border-radius:5px;font:inherit;font-size:.9rem;padding:.44rem .68rem;color:#16385b}input{flex:1;min-width:200px}button{cursor:pointer}button[aria-pressed=true]{background:#173e66;color:white}nav{z-index:2;display:flex;position:sticky;top:0;flex-wrap:wrap;gap:.5rem;align-items:center;background:#fff;padding:.8rem 0;border-bottom:1px solid #98aec3}p{margin:.4rem 0 1rem}em{font-style:normal;font-size:.85em;color:#91572f}#labels td:first-child{width:33%;font-weight:560}#labels td:last-child{width:15%;white-space:nowrap}#labels td:nth-child(2){width:34%}#labels td:nth-child(3){width:18%}#sources td:first-child{width:40%}#sources a{padding:.18rem .1rem}#labels td:nth-child(3) a{display:block}
@media(max-width:700px){body{font-size:15px}h1{font-size:1.42rem}nav{padding:.45rem 0}table{font-size:.88em}td,th{padding:.5em .3em}#labels td:first-child{width:46%}#labels td:nth-child(2){width:32%}#labels td:nth-child(3){width:22%}#labels td:last-child,#labels th:last-child{display:none}#labels td:nth-child(2) small{display:block}nav small{display:none}a{line-height:1.8}}
"""
def page(tag,head,intro):
 return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{head} · {title}</title><style>{css}</style></head><body><div class="type">{title}　/　{tag}</div><h1>{head}</h1><p>{intro}</p>'
def table(h,rows,ident):
 return '<table id="'+ident+'"><thead><tr>'+''.join('<th>'+k+'</th>' for k in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(t)+'</td>' for t in row)+'</tr>' for row in rows)+'</tbody></table>'
def weblink(tag,txt):
 return f'<a href="{quote(web.name)}#{tag}">{html.escape(txt)}</a>'
def plink(pn,txt):
 return f'<a href="{quote(path.name)}#page={pn}">{html.escape(txt)}</a>'
indexfile=dest/'命题与证明索引.html'
acc=page('全书索引','命题、例题与证明索引','选择条目名称进入交互版原段，选择页码进入 PDF。可按编号、题名、所在节或章节内容检索。')
acc+='<nav><input type="search" aria-label="检索主题、章节或定理编号" placeholder="检索主题或编号，例如 6.3、边界通量、复乘"><select aria-label="类型">'+''.join('<option>'+k+'</option>' for k in ['全部','定义','定理','命题','推论','引理','例','构造','手稿输入','习题','解答'])+'</select><button>重置</button><small id="total"></small></nav>'
ilist=[]
lookup={lab:(pn,aid) for pn,lab,aid,*_ in allanchors}
ok(len(lookup)==len(labels),'duplicate ID')
for pn,lab,aid,secname,num,ctitle in allanchors:
 cell='—'
 if lab.startswith(('习题','解答')):
  tag=('解答' if lab.startswith('习题') else '习题')+lab[2:]
  pp,target=lookup[tag]
  cell=weblink(target,tag)
 ilist.append((weblink(aid,lab),html.escape(secname)+'<br><small>'+html.escape(num+'　'+ctitle)+'</small>',plink(pn,'第 '+str(pn)+' 页'),cell))
acc+=table(['编号及名称','所在章节','PDF','对应条目'],ilist,'labels')
acc+="""<script>
const q=document.querySelector('input'),cat=document.querySelector('select'),count=document.querySelector('#total')
function norm(s){return s.toLowerCase().replace(/\\s/g,'')}
const list=[...document.querySelectorAll('tbody tr')].map(e=>[e,norm(e.cells[0].textContent),norm(e.cells[0].textContent+e.cells[1].textContent)])
function filter(){let n=0,v=norm(q.value);for(let [e,label,text] of list){let show=(cat.value==='全部'||label.split(/[0-9A-D]/i)[0].includes(cat.value))&&text.includes(v);e.hidden=!show;if(show)n++}count.textContent='共 '+n+' 条'}
q.oninput=cat.onchange=filter;document.querySelector('button').onclick=()=>{q.value='';cat.selectedIndex=0;filter()};filter()
</script></body></html>"""
indexfile.write_text(acc)
import os
archives=Path(os.environ.get('ATG_LIBRARY_DIR','../outputs'))
sources=archives/'算术张量几何文献库'
paired=next((archives/'数学天书中的证明-第六版研究译稿').glob('*中英对照.pdf'))
cache={}
def filefor(k):
 if k not in cache:
  if k=='pair':file=paired
  elif k=='book':file=path
  else:file=next(sources.glob('*/'+k+' *.pdf'))
  cache[k]=(file,pdf.open(file))
 return cache[k]
def link(k,n,t):
 f,doc=filefor(k);ok(1<=int(n)<=len(doc),k,n)
 import os
 return f'<a target="_blank" rel="noopener" href="{quote(Path(os.path.relpath(f,dest)).as_posix())}#page={n}">{html.escape(t)}</a>'
slist=[
 ('sun', [('A01', 3, '推论 1.2'), ('A01', 27, '定理 8.1')]),
 ('one', [('A01', 1, '问题'), ('A01', 6, '一刀的秩')]),
 ('history', [('E01', 25, '定理 5.3'), ('A01', 7, '切割积分')]),
 ('three', [('E01', 2, '定理 1.1'), ('A01', 3, '等秩反例'), ('A01', 7, '直尺反例')]),
 ('four', [('A01', 92, '定理 A.1'), ('A01', 96, '式 (A.7)')]),
 ('five', [('A01', 6, '定理 2.1'), ('X06', 1, '秩一近似')]),
 ('six', [('A01', 4, '域迹'), ('A01', 16, '定理 5.8'), ('A01', 27, '定理 8.1'), ('A01', 79, '定理 16.4')]),
 ('seven', [('G02', 94, '题目'), ('G02', 97, '定理 14.3'), ('E01', 16, '整数构造'), ('E01', 29, '推论 6.2')]),
 ('arithmetic', [('A02', 6, '定理 A.1'), ('A15', 3, '定理 1.3'), ('A15', 14, '推论 2.2'), ('A14', 1, '定理 1.2'), ('A14', 173, '非 Wieferich 素数')]),
 ('modular', [('A01', 12, '模比较'), ('A01', 16, '存在定理')]),
 ('ports', [('A01', 23, '边界通量'), ('A01', 29, '校验与投影'), ('A01', 30, '位置选择')]),
 ('lifting', [('A01', 19, '引理 6.2'), ('A01', 20, '分解矩阵')]),
 ('reserve', [('A01', 18, '定理 6.1'), ('A01', 21, '证明')]),
 ('ledger', [('A01', 23, '引理 7.1')]),
 ('copy', [('A01', 24, '辅助表')]),
 ('middle', [('A01', 25, '中点')]),
 ('poles', [('A01', 26, '边界证明')]),
 ('loosen', [('A01', 23, '引理 7.1')]),
 ('probes', [('A01', 9, '命题 3.3'), ('A01', 22, '延拓')]),
 ('average', [('A01', 28, '引理 8.2'), ('A01', 29, '变号')]),
 ('closing', [('A01', 30, '合计'), ('A01', 31, '定理收尾')]),
 ('thresh', [('A01', 31, '定理 8.3')]),
 ('circle', [('A01', 27, '定理 8.1'), ('A01', 29, '平方平均')]),
 ('wedge', [('A01', 3, '定理 1.1')]),
 ('bridge', [('A01', 27, '定理 8.1')]),
 ('transfer', [('A01', 79, '定理 16.4')]),
 ('lift', [('A12', 29, '定理 4.2'), ('A12', 30, '引理 4.3'), ('A01', 92, '定理 A.1'), ('A01', 8, '命题 3.1')]),
 ('chapters', [('A01', 97, '定理 B.1'), ('A01', 92, '定理 A.1')]),
 ('reading', [('G01', 25, '图解'), ('E07', 1, '向日葵')]),
]
slist.sort(key=lambda r:chmap[r[0]])
local=page('本地文献库','原文对读','下列链接指向本机文献库和第六版研究译稿。页码均为 PDF 文件页。读者如单独使用阅读包，可在讲义文献索引和正文中查找公开链接。')
local+='<h2>讲义与研究手稿</h2>'
def srcdesc(label):
 return {'直尺反例':'直和反例','一刀的秩':'展平秩','辅助表':'辅助张量','合计':'总误差','定理收尾':'定理证明'}.get(label,label)
local+=table(['本讲义各章','原始文献与页码'],[(link('book',chmap[k],next(u['t'] for u in items if u['name']==k)),''.join(link(sk,p,sk+'　'+srcdesc(label)+' · '+str(p)) for sk,p,label in targets)) for k,targets in slist],'sources')
local+='<h2>《数学天书中的证明》第六版</h2><p>各章对应的数学内容见'+link('book',chmap['chapters'],'附录 D')+'。</p><nav>'+''.join(f'<button aria-pressed="{str(k=="全部").lower()}">{k}</button>' for k in ['全部','直接','相关','背景'])+'</nav>'
lines=[]
for a,b in zip(rows,refs):
 num,desc=a[0].strip().split('　',1)
 g=a[1].strip('* ')
 lines.append((num,desc.split('，')[0],g,link('pair',b[7],'对照 '+str(b[7]))+link('S04',b[7],'英文 '+str(b[7]))))
local+=table(['章','主题','关系','文件页'],lines,'topics')
local+="""<script>let rs=document.querySelectorAll('#topics tbody tr'),bs=document.querySelectorAll('button');bs.forEach(b=>b.onclick=()=>{bs.forEach(a=>a.setAttribute('aria-pressed',a===b));rs.forEach(r=>r.hidden=b.textContent!=='全部'&&r.cells[2].textContent!==b.textContent)})</script></body></html>"""
(dest/'本地原文对读.html').write_text(local)
for a in ht.fromstring(local).xpath('//a'):ok((dest/unquote(a.get('href').split('#')[0])).is_file(),a)
print('local',len(ht.fromstring(local).xpath('//a')),'links',Counter(r[2] for r in lines))
ex=dest/'例题验算'
ex.mkdir(exist_ok=True)
res=[]
for f in [Path('verify_examples.py'),*sorted(Path('experiments').glob('*.py'))]:
 shutil.copyfile(f,ex/f.name)
 result=subprocess.check_output([sys.executable,'-I','-B','-S','-O',str(ex/f.name)],text=True)
 res.extend([f.name,result,''])
ok(len(list(ex.glob('*.py')))==7,'tests')
(ex/'验算记录.txt').write_text('\n'.join(res))
toc=['# '+title,'讲义包括六编、四篇附录和文献索引。PDF 与离线交互版中的章号、命题编号及习题编号相同。各章文件内的数学公式采用 KaTeX 语法。','[阅读 PDF]('+path.name+')　[交互版]('+web.name+')　[命题与证明索引]('+indexfile.name+')','本目录的例题验算程序使用 Python 标准库。验算记录仅覆盖列出的有限实例与数值估计。']
for pname,desc,ls in json.load(open('parts.json')):
 toc.extend(['## '+pname,desc])
 tab=['| 分章书稿 | PDF 页码 | 交互版 |','|---|---|---|']
 for nm in ls.split():
  e=next(k for k in order if k['name']==nm)
  n=chmap[nm]
  tab.append('| ['+e['num']+'　'+e['t']+'](分章书稿/'+e['fn']+') | ['+str(n)+']('+path.name+'#page='+str(n)+') | [定位]('+web.name+'#'+nm+') |')
 toc.append('\n'.join(tab))
readfile=dest/'阅读目录.md'
readfile.write_text('\n\n'.join(toc)+'\n')
bundle=dest/(title+'-完整阅读包.zip')
files=[z for z in [web,path,readfile,indexfile,*sorted(src.rglob('*')),*sorted(ex.rglob('*'))] if z.is_file() and z.name!='.DS_Store']
with zipfile.ZipFile(bundle,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for f in files:z.write(f,f.relative_to(dest.parent))
with zipfile.ZipFile(bundle) as z:
 ok(not z.testzip(),'zip')
 for f in files:ok(z.read(str(f.relative_to(dest.parent)))==f.read_bytes(),f)
print('Exercises',len([x for x in labels if x[1].startswith('习题')]))
print('Chapters',len(order),'Han',sum(len(han((src/e['fn']).read_text())) for e in order))
print('zip',len(files),'items',bundle.stat().st_size,'bytes')
print('OK',hashlib.sha256(path.read_bytes()).hexdigest())
