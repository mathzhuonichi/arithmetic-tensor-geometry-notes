"""在仓库根目录运行 python3 tools/verify.py ，仅使用标准库。"""
from pathlib import Path
import csv
import hashlib
import zipfile
import sys

root = Path(__file__).resolve().parents[1]
archive = root / 'outputs'
book = archive / '算术张量几何讲义'
docs = archive / '算术张量几何文献库'
db = docs / '09_书目与引文'

def digest(p):
    sha = hashlib.sha256()
    with p.open('rb') as fp:
        for block in iter(lambda: fp.read(1024 * 1024), b''):
            sha.update(block)
    return sha.hexdigest()

def require(value, *info):
    if not value:
        raise SystemExit("校验失败  " + ' '.join(map(str, info)))

def table(filename):
    with (db / filename).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

rows = table('全部PDF清单.csv')
paths = {docs / item['本地相对路径'] for item in rows}
require(len(paths) == len(rows) == 116 and paths == set(docs.rglob('*.pdf')), 'PDF 目录与清单不一致')
for item in rows:
    pdf = docs / item['本地相对路径']
    require(pdf.stat().st_size == int(item['字节数']) and digest(pdf) == item['SHA-256'].lower(), pdf)
core = table('核心论文45条参考文献.csv')
missing = [int(item['参考文献表顺序']) for item in core if not (docs / item['本地路径']).is_file()]
require(len(core)==45 and sorted(missing)==[17,18,24], 'A01 核心文献缺失项发生变化', missing)
print('文献库 116 份 PDF 与逐篇校验值一致。A01 的 45 条引文中有 42 条附本地文本。')
ms = book / '分章书稿'
require(len(list(ms.glob('*.md'))) == 49, '分章书稿')
require(len(list((ms / '图').glob('*.svg'))) == 22, '图件')
require(digest(book / '算术张量几何讲义.pdf') == 'a735ca2510a3f408583c38d1ca9269550b43b5a89798fb654ea1f577c2b3bdd1', '512 页归档本')
for z in archive.rglob('*.zip'):
    with zipfile.ZipFile(z) as fp:
        require(fp.testzip() is None, z)
print('原排版 PDF、49 份正文文件、22 幅插图和附带压缩包均通过检查。')
checks = root / 'SHA256SUMS'
if checks.exists():
    checked = set()
    for line in checks.read_text(encoding='utf8').splitlines():
        sha, rel = line.split('  ', 1)
        p = root / rel
        require(root in p.resolve().parents and p.is_file() and digest(p) == sha, rel)
        checked.add(rel)
    expected = {str(p.relative_to(root)) for p in archive.rglob('*') if p.is_file() and not p.name.startswith('.')}
    require(expected <= checked, '输出目录存在未登记文件', expected - checked)
    print('清单中所有', len(checked), '份文件的 SHA-256 一致。')
import re
from urllib.parse import unquote
latex = root / 'tex'
chapters = sorted((latex/'text').glob('*.tex'))
require(len(chapters)==49 and len(list((latex/'figures').glob('*.pdf')))==22,'XeLaTeX 工程不完整')
count = 0
for ch in chapters:
    md = next(ms.glob(ch.stem+'-*.md'))
    a = re.findall(r'\$\$\n(.*?)\n\$\$|\$([^$\n]+)\$', md.read_text(encoding='utf8'), re.S)
    b = re.findall(r'\\begin\{ATGdisplay\}\n(.*?)\n\\end\{ATGdisplay\}|\$([^$\n]+)\$', ch.read_text(encoding='utf8'), re.S)
    require([tuple(y.strip() for y in x) for x in a]==[tuple(y.strip() for y in x) for x in b],ch,'公式次序或内容不同')
    count += len(a)
require(count==12801,'公式总数',count)
print('49 份分章 TeX 稿与定稿逐式相符，共', count, '个数学环境。')
for article in (root/'README.md',root/'文献目录.md'):
    for loc in re.findall(r'\]\(([^)\n]+)\)',article.read_text(encoding='utf8')):
        if loc.startswith(('https://','http://','#')):continue
        require((article.parent/unquote(loc.split('#')[0])).exists(),article,loc)
