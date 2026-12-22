from pathlib import Path
from chapters import *
import re
D=Path('text')
seq=[]
cons=[]
codes=[]
typs=dict(zip('defin lemma prop thm inputthm cor exmp construction counterex'.split(),zip('定义 引理 命题 定理 定理 推论 例 构造 反例'.split(),'Definition Lemma Proposition Theorem Theorem Corollary Example Construction Counterexample'.split())))
for n,key in KEY.items():
 file=D/(f'{n:02d}.tex')
 assert file.is_file(), file
 s=file.read_text()
 assert s.startswith(r'\ch{'+key+'}'),(s[:124],key)
 if n in PARTS:
  r,zh,en=PARTS[n]
  cons.append(r'\tocpart{'+r+'}{'+zh+'}{'+en+'}')
  codes.append(r'\csdef{partname'+key+r'}{\bi{第'+dict(zip('I II III IV V VI VII VIII'.split(),'一二三四五六七八'))[r]+'编\\enspace '+zh+'}{Part '+r+'\\enspace '+en+'}}')
 sec=re.findall(r'^\\sct\{([a-zA-Z0-9-]+)\}',s,re.M)
 cons.append(r'\begin{minipage}{\linewidth}\vspace{2pt}\itemch{'+key+'}')
 cons.extend(r'\itemsc{'+j+'}' for j in sec)
 cons.append(r'\end{minipage}\par')
 seq.append(r'\input{text/'+file.stem+'}%')
 for typ,lab in re.findall(r'\\('+'|'.join(typs)+r')\{([^}]+)\}',s):
  z,e=typs[typ]
  codes.append(r'\csdef{kind-'+lab+r'}{\bi{'+z+'}{'+e+'}}')
(D/'sequence.tex').write_text('\n'.join(codes)+'\n'+r'\newcommand{\foreachchapter}{%'+'\n'+'\n'.join(seq)+'\n}\n')
tt=r'''\backpart{contents}{目录}{Contents}
\begingroup
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}\linespread{\bi{1.014}{1.024}}\selectfont
\newcommand{\tocpart}[3]{\par\addvspace{9pt}\Needspace{128pt}{\hd\fontsize{11}{14}\selectfont \textcolor{brick}{#1}\quad\color{ink}\bi{#2}{#3}\par}\nobreak\vspace{3pt}\hrule height .35pt\nobreak\vspace{2pt}}
\newcommand{\itemch}[1]{\par\addvspace{3pt}\noindent\hyperref[ch:#1]{\makebox[2.1em][l]{\hd\textcolor{ink}{\ref*{ch:#1}}}\textcolor{ink}{\bfseries\nameref*{ch:#1}}\hfill{\bfseries\pageref*{ch:#1}}}\par\nobreak}
\newcommand{\itemsc}[1]{\par\noindent{\small\hspace*{2.4em}\hyperref[sc:#1]{\makebox[3.25em][l]{\textcolor{slate}{\ref*{sc:#1}}}\textcolor{ink}{\nameref*{sc:#1}}\nobreak\hspace{.5em}{\color{slate!55}\leaders\hbox to .66em{\hss.\hss}\hfill}\hspace{.6em}\pageref*{sc:#1}}\par}}
\newcommand{\itemend}[1]{\par\addvspace{3pt}\noindent\hyperref[ch:#1]{\textcolor{ink}{\bfseries\nameref*{ch:#1}}\hfill\pageref*{ch:#1}}\par}
'''
def extras(name):
 return ''.join(r'\itemend{'+e+'}\n' for e in re.findall(r'\\backpart\{(\w+)\}',(D/(name+'.tex')).read_text()))
(D/'contents.tex').write_text(tt+extras('front')+'\n'.join(cons)+'\n\\medskip\\Needspace{60pt}\n'+extras('end')+'\\endgroup\n')
print(len(seq),'chapters,',len([t for t in cons if t.startswith(r'\itemsc')]),'sections,',len([t for t in codes if t.startswith(r'\csdef{kind-')]),'statements')

