"""根据归档目录生成 GitHub 可读的逐篇索引。"""
import csv
from pathlib import Path
from urllib.parse import quote
from itertools import groupby

root = Path(__file__).resolve().parents[1]
docs = root / "outputs" / "算术张量几何文献库"
csvfile = docs / "09_书目与引文" / "全部PDF清单.csv"
with csvfile.open(encoding='utf-8-sig', newline='') as f:
    rows = sorted(csv.DictReader(f), key=lambda d: d['本地相对路径'])
def safe(path):
    return str(path).replace(' ', '%20').replace('(', '%28').replace(')', '%29').replace('#', '%23')
def cell(s):
    return s.replace('|','&#124;').replace('\n',' ').strip()
out = ['# 文献分册索引',
       '按文献库的归档编号排列。题名链接指向本仓库中的文件，来源链接用于回查出版信息和版本。库中有 116 份独立 PDF，另有[全部题录与校验值]('+safe(csvfile.relative_to(root))+')。']
for folder,group in groupby(rows,lambda d: d['本地相对路径'].split('/')[0]):
    docs_in_group=list(group)
    out += ['## '+folder.split('_',1)[1]+'（'+str(len(docs_in_group))+' 份）','| 编号 | 中文检索名 | 页数 | 原始来源 |\n|---|---|---:|---|']
    for r in docs_in_group:
        actual=docs/r['本地相对路径']
        assert actual.is_file()
        url=r['来源']
        src='[来源]('+safe(url)+')' if url.startswith(('https://','http://')) else cell(url)
        out[-1]+='\n| {} | [{}]({}) | {} | {} |'.format(r['编号'],cell(r['中文检索名']),safe(actual.relative_to(root)), r['PDF页数'],src)
(root/'文献目录.md').write_text('\n\n'.join(out)+'\n',encoding='utf8')
