"""Audit both books. Requires PyMuPDF. Optional ATG_REFERENCES enables offline citation checks."""
from pathlib import Path
from collections import Counter, defaultdict
import json
import os
import re
import unicodedata

import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'build'
text = '\n'.join(p.read_text(encoding='utf-8') for p in sorted((ROOT/'text').glob('*.tex')))
target_pages = set(re.findall(r'\\citeppr\{(\w+)\}\{(\d+)\}', text))
urls = dict(re.findall(r'\\def\\url(\w+)\{([^\n{}]+)\}', (ROOT/'sources.tex').read_text()))
unescape = lambda s: re.sub(r'\\([%#_&])', r'\1', s)
sites = {unescape(s) for s in re.findall(r'\\href\{(https://[^}]+)\}', text)}
sites |= {unescape(urls[key]) + '#page=' + num for key, num in target_pages}
expected = {'ch':49, 'sc':215, 'st':375, 'eq':256, 'ex':150, 'sol':150}
bad = []
def verify(cond, *args):
    if not cond:
        bad.append(args)
        if len(bad)<=25:
            print('FAIL', *args)

def check_sources(folder):
    patterns = json.loads((ROOT/'tests'/'references.json').read_text())
    checked = 0
    for k,d in patterns.items():
        with pdf.open(Path(folder)/(k+'.pdf')) as doc:
            for n,pattern in d.items():
                verify((k,n) in target_pages,k,n,'unused')
                s = unicodedata.normalize('NFKC',doc[int(n)-1].get_text())
                verify(re.search(pattern,' '.join(s.split()),flags=re.I),k,n,pattern)
                checked+=1
    print('Offline source checks:',len(patterns),'works,',checked,'page targets')

def labels(lang):
    table={}
    aux=(BUILD/(lang+'.aux')).read_text(encoding='utf-8')
    for row in aux.splitlines():
        m=re.fullmatch(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}.*\}\{([^{}]+)\}\{\}\}',row)
        if m:
            key,value,page,target=m.groups()
            verify(key not in table,lang,'duplicate label',key)
            table[key]=value,page,target
    counts=Counter(k.split(':')[0] for k in table)
    verify(counts==expected,lang,'incorrect counts',counts)
    return table

def check(lang):
    log=(BUILD/(lang+'.log')).read_text(encoding='utf-8')
    for err in ['Warning:', 'LaTeX Error','Overfull','Underfull','Missing character:',
                'undefined references', 'multiply defined','Label(s) may have changed']:
        verify(err not in log,lang,err)
    table=labels(lang)
    targets=defaultdict(set)
    refs=set()
    nlinks=0
    with pdf.open(BUILD/(lang+'.pdf')) as doc:
        dest=doc.resolve_names()
        pages={page.get_label():i for i,page in enumerate(doc)}
        verify(len(pages)==len(doc),lang,'repeated page numbers')
        for i,page in enumerate(doc):
            box=page.rect
            verify(abs(box.width*25.4/72-178)<.03 and abs(box.height*25.4/72-252)<.03,lang,i+1,'trim')
            # Force every page through a PDF renderer to catch unreadable page streams.
            im=page.get_pixmap(matrix=pdf.Matrix(.6,.6),colorspace=pdf.csGRAY)
            verify(im.width>0 and im.height>0,lang,i+1,'render')
            txt=page.get_text()
            for key in ['??','\ufffd','A01','E01','\u25a1']:
                verify(key not in txt,lang,i+1,'invalid text',key)
            if lang=='en':
                verify(not re.search('[\u3400-\u9fff，。？！；]',txt),lang,i+1,'unexpected CJK')
            else:
                for key in ['展平秩','切割秩','谱代价','谱价格','付费']:
                    verify(key not in txt,lang,i+1,'obsolete term',key)
            words=page.get_text('words')
            body=[w for w in words if 53<w[1]<656]
            verify(body and max(w[3] for w in body)>181,lang,i+1,'short page')
            for w in words:
                verify(19<w[0] and w[2]<box.width-19 and 5<w[1] and w[3]<box.height-6,lang,i+1,'margin',w[:5])
            for a in page.get_links():
                nlinks+=1
                if 'uri' in a:
                    uri=a['uri']
                    verify(uri.startswith('https://') and not re.search(r'\s',uri),lang,'URI',uri)
                    refs.add(uri)
                else:
                    key=a.get('nameddest','')
                    verify(key in dest and 0<=dest[key]['page']<len(doc),lang,i+1,'link',key)
                    targets[i].add(key)
        verify(refs==sites,lang,'unexpected or missing URLs',refs^sites)
        bookmarks={}
        for level,title,pn,action in doc.get_toc(simple=False):
            name=action.get('nameddest')
            verify(title.strip() and not re.search(r'(\?\?|\ufffd)',title),lang,'title',title)
            verify(name in dest and 0<pn<=len(doc) and dest[name]['page']==pn-1,lang,pn,'bookmark',title)
            verify(name not in bookmarks,lang,'duplicate bookmark',name)
            bookmarks[name]=title
            if name.startswith('section.') and level==2:
                top=doc[pn-1].rect.height-action['to'].y
                if top>495:
                    ys=[w[1] for w in doc[pn-1].get_text('words') if top-8<w[1]<655]
                    verify(ys and max(ys)-min(ys)>15,lang,pn,'orphan heading',title)
        verify(Counter(l for l,_,_ in doc.get_toc())=={1:expected['ch'],2:expected['sc'],3:expected['st']},lang,'outline counts')
        first=pages[table['ch:contents'][1]]
        last=pages[table['ch:crt'][1]]
        toc=set.union(*(targets[i] for i in range(first,last)))
        for key,(num,lab,anchor) in table.items():
            verify(anchor in dest and dest[anchor]['page']==pages[lab],lang,key,'label destination',lab,anchor)
            if key.startswith(('ch:','sc:','st:')):
                verify(anchor in bookmarks,lang,key,'missing bookmark')
                if key.startswith('st:'):
                    verify(num in bookmarks[anchor],lang,key,'incorrect statement number')
            if key.startswith(('ch:','sc:')) and key!='ch:contents':
                verify(anchor in toc,lang,key,'missing from contents')
            if key.startswith('ex:'):
                sol='sol:'+key[3:]
                verify(num==table[sol][0],lang,key,'mismatched solution')
                for a,b in ((key,sol),(sol,key)):
                    verify(table[b][2] in targets[pages[table[a][1]]],lang,a,b,'missing link')
        print(lang,len(doc),'pages,',len(bookmarks),'bookmarks,',nlinks,'links,',len(refs),'distinct external URLs')
    return {k:v[0] for k,v in table.items()}

if __name__=='__main__':
    nums=[check(lang) for lang in ('en','zh')]
    verify(nums[0]==nums[1],'Numbering differs between books')
    if os.getenv('ATG_REFERENCES'):
        check_sources(os.environ['ATG_REFERENCES'])
    if bad:
        raise SystemExit(f'{len(bad)} failure(s).')
    print('Numbering, page content, links and navigation verified in both editions.')

