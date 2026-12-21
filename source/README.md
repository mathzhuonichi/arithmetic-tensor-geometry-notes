# 《算术张量几何讲义》原版排印源稿

本目录保存 512 页版的 Markdown 主稿、数学排版程序和图形源码。原版以 KaTeX 排公式，由 Chrome 打印，随后添加书签并校验正文。另行编排的 XeLaTeX 工程可独立使用。

## 文件组织

- `text/` 中的 49 份主稿包括前言、导论、42 章正文、4 篇附录和文献索引。`index.txt` 指定章号与文件名，`parts.json` 指定分编和顺序。
- `draw.js` 生成 22 幅参数化 SVG 图。每幅图的默认参数同时用于分章书稿和印刷版。`interactive.js` 实现滑动控件、检索、习题与解答互跳。
- `build.cjs` 处理主稿、式子、目录和图形，生成离线交互版与分章书稿。`book.css` 定义网页和印刷样式。
- `publish.cjs` 通过 Playwright 调用 Chrome 分页，输出页面布局和未加书签的 PDF。`finalize.py` 进行版面及内容核对，生成带书签的成书、索引和阅读包。`chap.json` 是《数学天书中的证明》第六版章节页码及 DOI 的核对表。
- `verify_examples.py` 和 `experiments/` 核对有限算例。`test.cjs` 在浏览器离线状态下检查索引、习题链接、公式字体与各图的全部参数位置。

## 重建

在本目录运行下列命令。完整构建所需文献库及译稿按仓库布局从相邻的 `../outputs/` 读取。程序将重排版写入 `build/算术张量几何讲义/`，保留仓库原版。

```sh
npm ci --ignore-scripts
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python rebuild.py --check
```

在 Windows 上，虚拟环境中的解释器路径为 `.venv\Scripts\python.exe`。若只需离线 HTML 和带图的分章 Markdown，安装 Node.js 依赖后运行 `npm run web` 即可。该步骤不需要 Python、Chrome 或本地文献库。

`CHROME_PATH` 可以指定 Chrome 或 Chromium 可执行文件的路径。`ATG_LIBRARY_DIR` 可以指定含有 `算术张量几何文献库` 和 `数学天书中的证明-第六版研究译稿` 两个子目录的本地路径。建议使用绝对路径。校验时会打开本地文献并检查引用页码，因此须保留两目录内的 PDF 及文件名。

## 参考环境与校验

本版核对环境为 macOS 27.2.1、Node.js 26.15.0、npm 11.21.3、Python 3.13.18、Google Chrome 159.0.8154.112。Node.js 依赖版本由 `package-lock.json` 锁定，Python 包由 `requirements.txt` 锁定。正文使用宋体和苹方，数式字体嵌入 HTML。若浏览器版本或中文字体不同，页数及换行可能变化。打印时间、PDF 内部标识和压缩包时间戳也可能不同。

本版共有 12,801 个数学环境、507 个带编号条目、1,011 个 PDF 书签和 88 对习题与解答。构建过程会核对 PDF 文字、目录、书签、链接及分章书稿。附加参数 `--check` 还会核对全部 1,811 个图形参数位置与桌面及移动端跳转。临时排版文件、重排版及查验截图已列入本目录的忽略清单。
