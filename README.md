# 算术张量几何讲义 · Lectures on Arithmetic Tensor Geometry

[中文完整版（240 页）](pdf/算术张量几何讲义.pdf) · [English edition (253 pages)](pdf/Lectures-on-Arithmetic-Tensor-Geometry.pdf) · [LaTeX 源码](tex/ATG-Lectures/) · [下载源码包](outputs/ATG-Lectures-TeX.zip)

中英文各一册，共八编四十三章，含 150 道习题及解答。两版的章节、定理、公式与习题编号一致。[引言](tex/ATG-Lectures/text/front.tex)从同时 adelic 比较定理的矩阵特例推出二次互反律。[第一章](tex/ATG-Lectures/text/02.tex)从中国剩余定理与张量限制讲起。一般的比较定理见[第 28 章](tex/ATG-Lectures/text/29.tex)定理 28.6。

Each edition contains 43 chapters in eight parts and 150 exercises with solutions. Both editions share the same numbering. The introduction derives quadratic reciprocity from the matrix case of simultaneous adelic comparison. Chapter 1 begins with the Chinese remainder theorem and tensor restriction. Theorem 28.6 gives the general comparison theorem.

在 [tex/ATG-Lectures](tex/ATG-Lectures/) 目录运行 `sh build.sh both` 可编译两版。详见[编译和校验说明](tex/ATG-Lectures/README.md)。

## 旧版归档

以下目录和章节编号适用于此前的六编四十二章中文版。

| 用途 | 入口 |
|---|---|
| 原排版与固定页码 | [512 页 PDF](outputs/算术张量几何讲义/算术张量几何讲义.pdf) · [逐章目录](outputs/算术张量几何讲义/阅读目录.md) |
| 用 LaTeX 编辑 | [主文件](tex/main.tex) · [分章 TeX](tex/text/) · [编译说明](tex/README.md) · [XeLaTeX 编译本](pdf/ATG-XeLaTeX.pdf) |
| 阅读交互图和检索定理 | [离线阅读包](outputs/算术张量几何讲义/算术张量几何讲义-完整阅读包.zip) · [交互版 HTML](outputs/算术张量几何讲义/算术张量几何讲义-交互版.html) |
| 重建原排版 | [构建说明](source/README.md) · [原始 Markdown](source/text/) · [例题验算](outputs/算术张量几何讲义/例题验算/) |
| 查文献 | [逐篇目录](文献目录.md) · [全部文献与校验值](outputs/算术张量几何文献库/09_书目与引文/全部PDF清单.csv) · [原始资料和源包](outputs/算术张量几何文献库/10_OpenAI原始资料/) |

原版采用 Markdown、KaTeX 和浏览器排版。TeX 工程由同一份定稿逐章转换，配有独立的矢量插图。两版的分页与书签层级不同，互引时请使用章号和定理号。下载离线阅读包后先解压，直接在浏览器中打开交互版或命题索引。要使用本地原文对读，请克隆仓库或下载完整仓库快照，保留各目录的相对位置。

### 旧版分编与重点章节

| 编次 | 章节 | 主题 |
|---|---|---|
| 一 | 1–8 | 张量限制与欧氏谱。参见[拉丁方与傅里叶分解](tex/text/04.tex)和[共享指标张量的双误差逼近](tex/text/06.tex)。 |
| 二 | 9–14 | 模比较、谱点公理和量词。参见[公理的独立性](tex/text/10.tex)。 |
| 三 | 15–25 | 从格点网络到边界通量，再到[双误差定理](tex/text/25.tex)。 |
| 四 | 26–29 | 误差阈值、域迹与整数提升。 |
| 五 | 30–38 | 二次互反律、函数域、分圆扩张与阿廷映射。 |
| 六 | 39–42 | 模曲线、Weil 配对、复乘点与[有限次谱判据](tex/text/42.tex)。 |

[附录 A](tex/text/A.tex) 区分可导出的定义条件、删除条件后失效的结论和特定证明的技术前提。第 42 章的判据针对已标记的算术作用，一般类域论仍需独立的算术输入。

## 参考文献的覆盖范围

文献库按 2026 年 12 月 20 日的本地快照归档。116 份 PDF 中包含 42 篇 OpenAI 手稿、69 份外部论文及讲义、5 份书籍材料。保留了文献原有的来源、版本与使用条件。本仓库仅供私人研究，部分第三方材料的再分发授权未核实。

- [A01 核心手稿](outputs/算术张量几何文献库/01_算术张量几何与应用/A01%20算术张量几何.pdf) 的 [45 条参考文献](outputs/算术张量几何文献库/09_书目与引文/核心论文45条参考文献.csv) 中有 42 条附全文或同文其他版本。R17、R18、R24 保留[书目和获取入口](outputs/算术张量几何文献库/09_书目与引文/待补全文3篇.ris)，尚无全文。
- [《数学天书中的证明》两版原书及对照表](outputs/算术张量几何文献库/08_数学天书中的证明/) 包含英文第六版与中文第四版。另存[第六版研究译稿与对照本](outputs/数学天书中的证明-第六版研究译稿/)，供跨版核对。
- [原始书目与引文](outputs/算术张量几何文献库/09_书目与引文/) 包含 BibTeX、RIS、引文索引与版本记录。[文献库说明](outputs/算术张量几何文献库/请先阅读.txt) 列出各组材料及补查范围。

## 一致性检查

在仓库根目录运行 `python3 tools/verify.py` 可验证归档文件的 SHA-256、逐篇 PDF 记录、压缩包和核心引文覆盖范围。校验仅涉及文件完整性。例题程序检验有限算例，文献中的存在定理和一般性结论仍须查阅原证明。
