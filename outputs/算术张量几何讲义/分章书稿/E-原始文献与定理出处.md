# 文献索引　原始文献与定理出处

本文关于欧氏谱及算术比较的陈述，按 [OpenAI 数学仓库的归档版本](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) 标注定理号和手稿页码。下列字母编号沿用配套文献库。个别手稿封面日期与目录日期不同，核对时以文件内容为准。文献中以预印本形式提出的主定理，在本讲义中均按相应手稿的结论引用。一般数学背景的出处列在各章使用处。

## 记号与引用约定

| 记号 | 含义 | 首次系统讨论 |
|---|---|---|
| $T\le_K U$ | 由 $U$ 经逐因子线性映射得到 $T$ | 定义 1.3 |
| $R_K(T),r_T(J)$ | 张量秩及沿 $J$ 的展平秩 | 第 1 章 |
| $D_I(d)$ | 在 $I$ 上共享一个 $d$ 值指标的对角张量 | 定义 1.2 |
| $\Delta(I)$ | 归一化平均投影宽度，平面内等于凸包半周长 | 第 2 章 |
| $F_S,H_S,\delta(S)$ | 谱点、对数谱值及全对角张量的对数尺度 | 定义 3.1、3.3 |
| $\mathcal P$ | 指定一族相容普通对数谱值的逐点上确界 | 第 3 章 |
| $\preceq_{\mathrm M}$ | 允许整除与范数误差的渐近模比较关系 | 定义 11.3 |
| $\mathscr C$ | 将允许序列的对数谱上确界按幂次归一化，再对下极限取下确界 | 定义 31.8 |

谱点 $F_S$ 在直和下可加。$H_S$ 在张量积下可加。对非零张量，$\mathcal P(T\otimes U)\le\mathcal P(T)+\mathcal P(U)$，因为左侧要求同一系统同时作用于两个因子。对于共享指标的乘积，其 $H_S$ 值与相容欧氏系统的选取无关，故此时等号成立。

## 渐近谱与平面几何

[Strassen，The asymptotic spectrum of tensors](https://doi.org/10.1515/crll.1988.384.102)。第 3 章使用张量限制、半环运算与谱点之间的关系。第 10 章讨论三项谱点公理的独立性，第 11 章在算术比较关系下重新考察谱点的存在性。

[E01　Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)。原文第 2 页定理 1.1 为相容系统的存在性，第 8 页给出谱空间的定义，第 25 页定理 5.3 为平均宽度公式。第 7 章的构造还涉及 E01 定理 4.1 及推论 6.2。关于交叉分解的早期构造，见 [Khoruzhii 的说明](https://lemmata.iol.berlin/crossing-decomposition)。

[E06　The matrix multiplication exponent is nine fourths](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026)。第 10 章最后一节引用该手稿推论 11.1 所给的三点谱点。命题 10.3 的公理独立性证明不依赖这项输入。

[E07　An exponential bound for sunflowers](https://github.com/openai/math/tree/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026)。定理 1.1 讨论固定瓣数的向日葵引理。该例可与第 7 章比较，辨认欧氏几何估计与额外算术约束各自的作用。

## 双误差估计的证明结构

[A01　Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)。第 1 至 4 页陈述问题和主要结论。矩阵估计与投影积分的局限见第 6 至 7 页。其后的证明在本书分为如下几段。

| 手稿位置 | 内容 | 讲义位置 |
|---|---|---|
| 定义 5.1、引理 5.2 至 5.5 | 模比较的运算性质与谱点 | 第 11 章 |
| 定理 5.8 | 模谱平坦空间的存在性，作为外部输入 | 定理 11.12 |
| 定理 6.1、引理 6.2 | 高精度逼近与模比较的联系 | 第 12 至 14 章 |
| 引理 7.1 | 边界通量引理的陈述和证明 | 第 18 至 21 章 |
| 定理 8.1、引理 8.2 | 格点构造、随机化、熵估计 | 第 15 至 17、23 至 25 章 |
| 定理 8.3 | 纯范数误差的改进估计 | 第 26、27 章 |
| 第 16 节 | 共轭嵌入、域迹与多项式表示 | 第 28 章 |
| 附录 A、B | 阿贝尔群码及带权外幂 | 第 4 章、附录 B、D |

定理 6.3 是本文先行陈述的平面二进版本。第 25 章从更一般的假设证明定理 25.1。其证明调用引理 18.8，而引理 18.8 的推导需要此前引入的模谱空间及高精度比较定理。因此，可以单独使用第 6 章的不等式，但若要查明证明所需的外部输入，必须同时查阅第二编。

## 各素数处的比较与数论应用

对任意 $x\in\mathbb Q^\times$，唯一分解定理给出[乘积公式](https://www.math.uh.edu/~minru/fields/dictionary.pdf#page=1)

$$
\ln|x|+\sum_p\ln|x|_p=0,\qquad |x|_p=p^{-v_p(x)}.
$$

例如 $x=12/5$ 时，三个有限处的贡献为 $-2\ln2,-\ln3,\ln5$。第 8 章以 Smith 不变因子为对象，证明矩阵形式的相应不等式。

[A02　Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026)。引言有二阶矩阵例。附录 A 的定理 A.1 讨论不同地方的谱比较，与 A01 定理 A.1 的群码公式有别。

[A15　Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026)。定理 1.3 对非零代数整数张量使用统一的几何泛函及各素数处的概率分布。在该文的自然对数尺度下，结论包含

$$
\begin{aligned}
P_\lambda(T)&\le H(T),\\
\sum_p\mathbb E_{\lambda,p}\bigl[H(T)-P_\lambda(T)\bigr]
&\le\lambda h_\infty(T).
\end{aligned}
$$

这里 $h_\infty$ 是各复嵌入下对数 Frobenius 范数的平均值。局部泛函 $P_\lambda$ 与本讲义的上确界 $\mathcal P$ 含义不同。定义 1.2 规定直和运算，推论 2.2 之后给出矩阵公式。

[A12　The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026)。第 29 章使用定理 4.2、引理 4.3 与式 (4.5) 的剩余域比较。引用范围限于这些结果及相应的前提。

[A14　The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/tree/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026)。第 8 章使用该文定理 1.2(ii)，并以此推导推论 8.4。关于所引估计在原稿中的证明，参见第 5.2、15.7 节及推论 15.14。

## 初等背景与辅助文献

[Aigner 与 Ziegler，Proofs from THE BOOK，第六版，Springer，2018](https://link.springer.com/book/10.1007/978-3-662-57265-8)。附录 D 使用原书的英文印刷页码。拉丁方和几何概率问题在本书按张量限制的需要重新组织。

[G02　Pengbin Feng 的导读](https://arxiv.org/abs/2612.21913)。第 14 章给出两种配对分解的估计，第 14.3 节讨论子矩阵方法的局限。几何构造另见 [G01　Yan Ru Pei 的图解](https://peabrane.github.io/files/pei-2026-arithmetic-tensor-geometry.pdf#page=25)。

最后两编的数论材料按证明所用结果在相应章节列出。第 38 章的局部域结构、第 40 章的模曲线代数模型及第 41 章的椭圆曲线理论各有独立前提。第 42 章的有限次判据仅使用定理 6.3 和第 31 章的标准形。把这个判据应用于具体数域时，仍须引入已经确定的算术作用。
