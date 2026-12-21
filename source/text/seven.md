# 两种配对分解的秩指数区域

## 问题与结论

考虑 $[d]^4$ 上的指示张量

$$
Y_{ijkl}=\mathbf 1_{i=k}\mathbf 1_{j=l}.
$$

给定非负的秩上界，求 $Y$ 关于两种不同展平的近似分解。具体地，设 $r,s\ge1$ 为整数，允许取零张量作为任一分量，要求

$$
\begin{aligned}
Z_{ijkl}&=U_{ijkl}+V_{ijkl},\\
U_{ijkl}&=\sum_{a=1}^{r}A_a(i,j)B_a(k,l),\\
V_{ijkl}&=\sum_{b=1}^{s}C_b(i,l)D_b(j,k).
\end{aligned}
$$

其中各函数取实数值。此条件等价于 $\operatorname{rank} U_{ij\mid kl}\le r$，$\operatorname{rank} V_{il\mid jk}\le s$。由于二分不同，无法由矩阵秩的次可加性直接估计 $Z$。

**例 7.1** 当 $d=2$ 时，令

$$
E=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
I=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

则

$$
\mathbf1_{i=k}\mathbf1_{j=l}=E_{ij}E_{kl}+I_{il}I_{jk}.
$$

这是二阶反对称张量的收缩恒等式，直接逐项计算即可验证。因此两个展平各取秩一能精确表示 $Y$。若对这一恒等式作 $n$ 次张量积，混合项会在某些坐标上按第一种二分分组，在其余坐标上按第二种二分分组。故逐位使用该恒等式并不能直接给出两种固定展平下的整体秩界。

令 $d=2^n$。考虑满足下列误差条件的分解，

$$
Y=Z+4G+L,\qquad 2Z,G\ \text{逐项为整数},\qquad
\|L\|_F\le d/16 .
$$

这里 $G$ 已提出因子四。整性条件施加于总和 $Z$，不要求两个分量分别满足。$Y$ 有 $d^2$ 个非零元，故相对误差上界为 $1/16$。若只将 $Y$ 的部分非零元置零且不加整除误差，则至多可改变 $\lfloor d^2/256\rfloor$ 个坐标。

**定义 7.2** 若对所有充分大的 $n$ 都存在这样的分解，且

$$
\log r\le \rho n+o(n),\qquad
\log s\le \sigma n+o(n).
$$

则称 $(\rho,\sigma)$ 为可行指数对，其中 $\rho,\sigma\ge0$。

**定理 7.3** 可行指数对的全体为第一象限中满足下式的点集，

$$
\boxed{\rho^2+\sigma^2\ge4.}
$$

这是 [Feng，G02 定理 14.3](https://arxiv.org/pdf/2612.21913v1#page=94)的固定精度特例。以下用第 6 章的谱估计证明必要性，用 E01 的整数分解定理证明充分性。定义中的 $o(n)$ 允许以多项式因子放大 $r,s$。特别地，若要求两个指数相等，则最小共同指数为 $\sqrt 2$。

<!-- FIG:arc -->

## 矩形嵌入与双误差下界

设 $c,t>0$ 且 $c^2+t^2=1$，将四个位置依次嵌入平面中的点

$$
(c,t),\quad(c,-t),\quad(-c,-t),\quad(-c,t).
$$

目标为两条对角线上的线张量之积。两条线段各长二，故 $w(Y)=4n$。矩形的半周长为 $\Delta=2(c+t)\le2\sqrt2$。由于对角线交于原点，第 6 章的格式上界给出 $\chi=0$。令

$$
\theta_0=2/3-\log(19/16)>0 .
$$

由 $b=1,q=2,\varepsilon\le1/16$ 得 $\theta\ge\theta_0$。又三项熵至多为 $\log3$，从而

$$
\mathcal P(Z)\ge4n-\Delta\,\frac{\log3}{\theta_0}.
$$

下界在全部允许的矩形上具有一致的常数误差。

## 两个辅助点给出的上界

固定 $h>0$。为构造 $U$，引入辅助点 $(h,0),(-h,0)$。从第一点向右侧两顶点、从第二点向左侧两顶点各引一条 $d$ 维线，并把两个辅助点用一条 $r$ 维线连接。每个辅助点的三个指标分别为两个原指标和分解指标 $a$。以 $A_a(i,j)$ 和 $B_a(k,l)$ 为局部线性泛函的系数，收缩即得 $U$。每条外侧线的长度为

$$
\sqrt{(c-h)^2+t^2}=\sqrt{1-2hc+h^2}.
$$

对 $V$，换用 $(0,h),(0,-h)$，连接两点的线维数为 $s$。限制单调性给出

$$
\begin{aligned}
\mathcal P(U)&\le4n\sqrt{1-2hc+h^2}+2h\log r,\\
\mathcal P(V)&\le4n\sqrt{1-2ht+h^2}+2h\log s .
\end{aligned}
$$

<!-- FIG:rectangle -->

收缩后两个张量均只在原来的四个位置有非平凡因子。由谱系统的相容性，可在原四点集上使用直和估计，故 $\mathcal P(U+V)\le\max\{\mathcal P(U),\mathcal P(V)\}+\Delta$。

## 参数优化与必要性

写 $A=\log r,B=\log s$。由 $\sqrt{1+u}\le1+u/2$，上、下界合并为

$$
\begin{aligned}
4n-\Delta\frac{\log3}{\theta_0}
&\le4n+2nh^2+\Delta\\
&\quad+2h\max\{A-2nc,B-2nt\}.
\end{aligned}
$$

令 $C=2\sqrt2(1+\log3/\theta_0)<14$。移项得

$$
\max\{A-2nc,B-2nt\}\ge-nh-\frac C{2h}.
$$

取 $h=\sqrt{C/(2n)}$ 使右端为 $-\sqrt{2Cn}$。记 $u=\sqrt{2Cn}$，则对任意正单位向量 $(c,t)$，至少有 $A+u\ge2nc$ 或 $B+u\ge2nt$。特别地，取

$$
(c,t)=\frac{(A+u,B+u)}{\sqrt{(A+u)^2+(B+u)^2}},
$$

即得 $\|(A+u,B+u)\|_2\ge2n$。再由三角不等式，

$$
\boxed{\sqrt{(\log r)^2+(\log s)^2}\ \ge\ 2n-2\sqrt{Cn}.}
$$

这同时给出了有限规模的估计。例如 $n=1024$ 时，不可能同时有 $r,s\le2^{1200}$，因为 $1200\sqrt2<2048-2\sqrt{14\cdot1024}$。将不等式除以 $n$ 并令 $n\to\infty$，即得必要性。

## 整数分解与充分性

若 $\rho\ge2$，则 $Y$ 关于第一种二分的展平为 $d^2$ 阶置换矩阵，取 $U=Y,V=0$ 即可。$\sigma\ge2$ 的情形对称。余下设 $0<\rho,\sigma<2$ 且 $\rho^2+\sigma^2\ge4$。

这里使用 E01 定理 4.1 的构造部分。取两个尺寸指数均为一，偏移量为 $\delta=\rho^2-2\in(-2,2)$。该定理给出两个维数 $d_X(m),d_Y(m)$，其对数均为 $m+o(m)$。相应两对对角指标的相等张量存在精确整数分解，两个指定展平的秩的对数分别至多为

$$
m\sqrt{2+\delta}+o(m),\qquad m\sqrt{2-\delta}+o(m).
$$

这一构造依赖外代数及维数计数，本文仅引用上述特例。

对每个 $n$，选取使两维数均不小于 $2^n$ 的最小 $m$。任给 $\eta>0$，当 $n$ 充分大时，$m=\lceil(1+\eta)n\rceil$ 已满足所需条件，由此最小者满足 $\limsup m/n\le1$。反过来，$m\to\infty$ 且 $n\le m+o(m)$，故 $m/n\to1$。将每一对对角指标限制到同一个 $2^n$ 元子集，两个展平的秩均不会增加。所得分解的指数至多为 $\rho$ 与 $\sqrt{4-\rho^2}\le\sigma$。取 $G=L=0$ 即得充分性。$\square$

## 习题

**习题 7.1** 只知道 $r\le 2^{n+o(n)}$ 时，求 $\log s/n$ 的渐近下界，并说明能否达到。

**习题 7.2** 若将相对误差上界 $1/16$ 改为固定的 $e$，其余参数不变，以上证明对哪些 $e$ 仍然成立？

## 习题解答

**解答 7.1** 有限规模估计给出 $\liminf(\log s)/n\ge\sqrt3$。取 $\delta=-1$，上面的整数分解达到指数对 $(1,\sqrt3)$。

**解答 7.2** 原证明只需 $\theta_0=2/3-\log(1+3e)>0$，即 $0\le e<(2^{2/3}-1)/3$。超过此区间说明当前估计不足，不能据此推断可行区域扩大。
