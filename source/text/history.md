# 凸包半周长与展平秩的积分表示

给定有限点集 $S\subset\mathbb R^2$，希望在它的二分上选取非负权重，使分离任意两点的二分权重之和恰等于其欧氏距离。第 1 章解出了三点情形。对更多的点，方程组不一定唯一确定权重。若要求权重来自平面上平移、旋转不变的直线测度，便得到一个对所有子集同时适用的积分公式。

## 投影宽度与周长

对单位向量 $u_\theta=(\cos\theta,\sin\theta)$ 和非空有限点集 $I$，记

$$
h_I(u)=\max_{x\in I}\langle x,u\rangle,\qquad
b_I(\theta)=h_I(u_\theta)+h_I(-u_\theta).
$$

前者为凸包的支撑函数，后者是凸包在方向 $u_\theta$ 上的投影长度。用 $\ell_{\theta,t}$ 表示直线 $\langle x,u_\theta\rangle=t$。固定 $\theta$ 时，使 $I$ 分布在两开半平面的 $t$ 构成一个长度为 $b_I(\theta)$ 的开区间。使直线通过 $I$ 中某一点的有限个参数不影响积分。

**定理 2.1（柯西投影公式的多边形情形）** 设 $\Delta(I)$ 为 $\operatorname{conv}(I)$ 的半周长。共线时取最远两点的距离，单点时取零。则

$$
\Delta(I)=\frac12\int_0^\pi b_I(\theta)\,d\theta.
$$

**证明。** 设凸包边向量为 $v_1,\ldots,v_m$。沿边界作一次正向遍历，投影由最小值增加到最大值，再下降到最小值。凸性保证两段分别单调。取投影总变差得到

$$
2b_I(\theta)=\sum_{j=1}^m|\langle v_j,u_\theta\rangle|.
$$

每一项在半圆上的积分为 $2\|v_j\|_2$。相加并除以四即得结论。共线时将线段按相反方向各计一次，单点时两边同为零。$\square$

[柯西关于投影的论文](https://www.e-rara.ch/download/pdf/5771524.pdf#page=2)中已有这类积分公式。它的离散近似不需要重构凸包边界。取 $m$ 个等距方向，令

$$
\Delta_m(I)=\frac{\pi}{2m}\sum_{j=0}^{m-1}b_I(j\pi/m).
$$

将 $b_I$ 写为各 $\langle x-y,u_\theta\rangle$ 的最大值可知，它是 Lipschitz 函数，常数至多 $\operatorname{diam}I$。在每个子区间上对左端点的误差积分，得到

$$
|\Delta_m(I)-\Delta(I)|\le\frac{\pi^2\operatorname{diam} I}{4m}.
$$

这一估计对同一有限集合的全部子集一致。以后处理有限个方向近似时，误差的一致性比逐个集合取极限更为重要。

## 平行线族的概率模型

取 $a>\operatorname{diam} S$。令 $\theta$ 在 $[0,\pi)$ 上均匀分布，$t$ 在 $[0,a)$ 上独立均匀分布，考察平行线族 $\ell_{\theta,t+ja}$，$j\in\mathbb Z$。至多一条直线分离 $S$ 中的点。给定 $\theta$，分离 $I$ 的概率等于 $b_I(\theta)/a$。由定理 2.1，

$$
\Pr(I\text{ 被分离})=\frac{2\Delta(I)}{\pi a}.
$$

此式还可由投针问题的初等解法导出。下述论证只用期望的线性性，可与 [Aigner、Ziegler 第 27 章](https://doi.org/10.1007/978-3-662-57265-8_27)及[巴比耶的原文](https://www.numdam.org/item/JMPA_1860_2_5__273_0.pdf#page=4)对读。

**命题 2.2（交点计数）** 长度为 $x$ 的固定线段与上述随机线族的交点个数的期望为 $2x/(\pi a)$，不要求 $x<a$。

**证明。** 由平移和旋转不变性，交点数的期望 $f(x)$ 仅依赖长度。分割线段时，分点在线族上的概率为零，故有

$$
f(x+y)=f(x)+f(y).
$$

$f$ 非负，因而单调。先对有理长度求值，再用单调性逼近任意实长度，得 $f(x)=cx$。对折线按重数计算，其期望为 $c$ 乘折线总长。

取直径为 $a$ 的圆。除相切情形外，恰有一条线与之相交，交点数为二。以圆的内接、外切正多边形作比较。凸性保证前者的交点数不超过二，后者至少为二。两周长都趋于 $\pi a$，故

$$
c\,\pi a=2,\qquad f(x)=\frac{2x}{\pi a}.
$$

$\square$

对凸多边形边界应用命题，每次分离对应两个交点，便再次得到概率公式。这个论证同时说明，为何在不限制线距时应统计交点的重数。

## 三点二分的精确权重

设 $A,B,C$ 构成非退化三角形，半周长为 $s$。记 $E$ 为三点被分离的事件，$E_A$ 为二分 $A\mid BC$ 的事件。在 $E$ 内，$E_A$ 的补事件正是 $B,C$ 被分离。因此

$$
\Pr(E_A)=\frac{2(s-BC)}{\pi a},\qquad
\Pr(E_A\mid E)=\frac{s-BC}{s}.
$$

另外两个权重由循环置换得到。此处 $s-BC$ 是从 $A$ 引向内切圆的切线长。由同一点引出的两条切线等长，故三段切线长满足

$$
t_A+t_B+t_C=s,\qquad
t_A=s-BC=\frac{AB+AC-BC}{2}.
$$

可参阅[《几何原本》卷四命题 4](https://cs.clarku.edu/~djoyce/java/elements/bookIV/propIV4.html)与[卷一命题 20](https://farside.ph.utexas.edu/books/Euclid/Elements.pdf#page=23)。当 $A$ 落在 $BC$ 上时，差 $s-BC$ 为零，与 $A$ 无法被直线单独分离一致。

**例 2.3** [海伦《度量术》卷一第 8 题](https://beta.perseus.tufts.edu/urn%3Acts%3AgreekLit%3Atlg0559.tlg006.1st1K-grc1%3A1/)采用边长为 $7,8,9$ 的三角形。设 $BC=7,CA=8,AB=9$。则 $s=12$，三个条件概率依次为

$$
\frac{5}{12},\qquad \frac{4}{12},\qquad \frac{3}{12}.
$$

单独固定法线方向平行于 $AB$，令 $A,B$ 的投影坐标为 $0,9$。由 $x^2-(9-x)^2=8^2-7^2$ 得 $C$ 的投影坐标 $x=16/3$。该方向上，分别分离 $A,B$ 的平移参数区间长度为 $16/3,11/3$，而 $C$ 所对应区间为空。对方向平均后才得到上面的条件概率。

<!-- FIG:heron -->

## 对数展平秩的积分

设 $T$ 是因子标记在 $S$ 上的非零张量。记 $J(\theta,t)$ 为落在 $\ell_{\theta,t}$ 正侧的点集。把两个平凡二分的展平秩约定为一。定义

$$
C(T)=\frac12\int_0^\pi\int_{\mathbb R}
\log r_T(J(\theta,t))\,dt\,d\theta .
$$

由于 $S$ 有限，被积函数有界，且只在有界的 $t$ 区间内非零。直线通过标记点时如何分配边界不影响积分。采用前述随机平行线族时，令 $r(T)$ 为其中唯一非平凡二分的展平秩，无此二分时取一，则

$$
C(T)=\frac{\pi a}{2}\,\mathbb E\bigl[\log_2 r(T)\bigr].
$$

**定理 2.4（共享指标的积分公式）** 设 $Y=\bigotimes_\nu D_{I_\nu}(d_\nu)$，则

$$
C(Y)=w(Y):=\sum_\nu\Delta(I_\nu)\log d_\nu .
$$

**证明。** 推论 1.7 给出

$$
\log r_Y(J)=\sum_\nu
 \mathbf 1_{\{J\text{ 分离 } I_\nu\}}\log d_\nu .
$$

逐项积分，分离 $I_\nu$ 的直线测度为 $\Delta(I_\nu)$。不同指标的分离事件无需相互独立。$\square$

例如在例 2.3 中，$C(T)=5\log r_T(A)+4\log r_T(B)+3\log r_T(C)$。三个点共用一个二值指标时取值为 $12$。若三条边各有一个独立的二值指标，每个单点展平的秩为四，故取值为 $24$。这也等于三条边的长度之和。

对任意非零张量，$C$ 在限制下不增，在张量积下可加。这两点直接来自命题 1.6。但从这两条性质不能推出适当的直和估计。第 3 章给出的反例将说明，积分公式本身尚不能取代欧氏谱系统。

### 高维的归一化

设 $P\subset\mathbb R^k$ 为非空有限集，$k\ge1$，$u$ 在单位球面上均匀分布，$e$ 为任一固定的单位向量。定义

$$
\Delta(P)=\frac{\mathbb E\bigl[\max_{x\in P}\langle x,u\rangle-
\min_{x\in P}\langle x,u\rangle\bigr]}
{\mathbb E|\langle e,u\rangle|}.
$$

由旋转不变性，分母与 $e$ 的选取无关。若 $P$ 由一条线段的两个端点组成，则分子恰为这条线段的长度乘以分母。平面上分母为 $2/\pi$，而宽度关于方向角的周期为 $\pi$，故此式与定理 2.1 的归一化一致。第 13 章以后在一般欧氏空间中使用此记号。

关于平均宽度与有限集距离的关系，参见 [Bryant 与 Tupper 的例 10 及命题 7、9](https://dmtcs.episciences.org/articles/2080)。它在张量几何中的使用见 [Zhou 的预印本](https://arxiv.org/pdf/2611.38525v3#page=78)、[A01 第 2 节](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)和 [E01 的定理 1.1、5.3](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)。

## 习题

**习题 2.1** 若 $a$ 任意，证明对所有分离 $S$ 的平行线分别计算对数展平秩后求和，其期望为 $2C(T)/(\pi a)$。

**习题 2.2** 若 $I\subseteq J$，证明 $\Delta(I)=\Delta(J)$ 当且仅当两个凸包相等。解释为何这不能推出把 $D_I(2)$ 限制成 $D_J(2)$。

## 习题解答

**解答 2.1** 固定 $\theta$，将各项积分的变量由 $t$ 改为 $t+ja$。所得区间在零测集之外恰好分割实轴。再对 $\theta$ 平均并代入 $C(T)$ 的定义。

**解答 2.2** 两宽度之差非负且连续，积分为零迫使它处处为零。又 $h_J(u)-h_I(u)$ 与反方向的同一差均非负，二者之和为零，故两支撑函数相同。有限维分离定理给出凸包相同。反向由定义即得。若在两端点之间增加一个标记，凸包不变，但新标记的单点展平秩由一变二，限制不可能成立。
