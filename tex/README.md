# 《算术张量几何讲义》XeLaTeX 源码

这套工程由当前版的分章 Markdown 稿转换而来，保留了前言、导论、正文四十二章、四篇附录、文献索引和二十二幅图。原版 PDF 由 KaTeX 与浏览器排版，本工程采用独立的中文书籍版式，页码随排版变化。对照阅读时请用章、节、命题和习题编号定位。

## 编译

安装带有中文语言包和 Fandol 字体的完整 TeX Live，在本目录执行下列命令。无需联网或启用 shell escape。

```sh
mkdir -p build
xelatex -halt-on-error -interaction=nonstopmode -output-directory=build main.tex
xelatex -halt-on-error -interaction=nonstopmode -output-directory=build main.tex
```

输出为 `build/main.pdf`。第一次编译生成目录和交叉引用数据，第二次将其写入正文。若改动篇章结构后仍提示交叉引用变动，再运行一次编译即可。也可直接使用 `latexmk -xelatex -outdir=build main.tex`。

## 文件与编辑

- [main.tex](main.tex) 规定全书顺序与各编名称。
- [preamble.tex](preamble.tex) 设置字体、版面、数学公式、表格与习题跳转。基础文档类为 `ctexbook`。
- [cover.tex](cover.tex) 用 TikZ 绘制封面。
- [text](text/) 含四十九份独立可编辑的分章文件。`00a` 和 `00b` 为前言与导论，`01` 至 `42` 为正文章节，`A` 至 `D` 为附录，`E` 为文献索引。
- [figures](figures/) 含二十二幅从原始 SVG 转换的矢量插图。各图保留交互版的默认参数，编译无需另行转换插图。

数学公式均使用原生 TeX 数学命令。行间公式的 ATGdisplay 环境只在公式过宽时按比例缩小。章内标号沿用分章稿的固定编号，增删定理或习题时需一并校正正文中的引用。点击习题或解答的编号可在二者之间切换。
