# Lectures on Arithmetic Tensor Geometry · 算术张量几何讲义

The English and Chinese editions each contain the full course in one volume.
The 44 chapters share section, theorem, equation and exercise numbers. Page
numbers depend on the language. Each exercise links to its solution at the back,
and the solution links back to the exercise.

两种语言各自成书，章节、定理、公式和习题的编号一致。主要证明随正文展开。
书末收录习题解答、文献说明、常用记号与主题索引。两版的页码因排版而异。

## Reading the lectures · 阅读建议

Start with the two tensors in the introduction. Page iv explains how to
follow the example through Theorem 22.6 and Section 23.3. The opening
chapters assume linear algebra, elementary congruences and calculus.
Parts IV and V use finite probability and entropy. Parts VI and VII assume
field extensions and Galois theory. Part VIII also uses complex analysis.

初读可从引言中的两个三阶张量入手。第 iv 页说明怎样用定理 22.6 读第 23.3 节，
再回头追溯证明。开篇用到线性代数、初等同余与微积分。第四、五编用到有限概率
空间与熵，第六、七编假定读者学过域扩张与 Galois 理论，第八编还用到单复变函数。

## Building the books · 编译

Run the following commands from this directory. The build was tested with
TeX Live 2026 on macOS. Use a full TeX Live installation with XeLaTeX,
xdvipdfmx, STIX Two Text and Math, TeX Gyre Heros, xeCJK and Fandol.
No network connection or external paper files are needed for compilation.

在本目录执行以下命令。推荐使用完整版 TeX Live。默认每种语言编译三遍，
以生成目录和交叉引用。编译无需联网，也无需另行下载参考文献。

```sh
sh build.sh both
```

- `sh build.sh en` builds `build/en.pdf`（英文版）.
- `sh build.sh zh` builds `build/zh.pdf`（中文版）.

## Editing and verification · 源文件与校验

The two entry points are `en.tex` and `zh.tex`. The common book structure
is in `book.tex`. Typography and notation are defined in `style.tex`.
Each chapter in `text/01.tex` through `text/44.tex` carries both languages.
Bibliographic URLs are defined in `sources.tex`. The generated files
`text/contents.tex` and `text/sequence.tex` are included.

改动章节结构或定理标识后，先执行 `python3 edit/sync.py` 再编译。编排次序和
分编标题见 `edit/chapters.py`。只改段落文字时直接重新编译即可。

With Python 3.10 or later, run `python3 edit/sync.py` before rebuilding
if you change the structure or statement keys. Update `edit/chapters.py`
when changing the chapter list or part titles.

```sh
python3 tests/examples.py
python3 tests/check_pdf.py
```

The first command uses the Python standard library to check numerical and
algebraic examples. The second requires PyMuPDF and a completed build of
both languages. It checks numbering, navigation, page content, and the URLs
embedded in the books. Optionally set `ATG_REFERENCES` to the directory
containing PDF copies of the cited works, named by the keys in
`tests/references.json` with the extension `.pdf`, for offline page checks.

第一项校验算例，仅用 Python 标准库。第二项须在两版编译完成后运行，依赖
PyMuPDF，检查编号、目录、链接和页面。若需核对引文页码，可将参考文献
按 `tests/references.json` 的键名存为 PDF，并将环境变量 `ATG_REFERENCES`
设为该目录。压缩包内不含第三方论文。
