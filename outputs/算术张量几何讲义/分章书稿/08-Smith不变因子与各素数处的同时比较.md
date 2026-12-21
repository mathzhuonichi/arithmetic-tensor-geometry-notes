# 第 8 章　Smith 不变因子与各素数处的同时比较

本章按 A15 的尺度约定，$\log$ 表示自然对数。以下首先讨论一个完全由整数线性代数解决的问题，然后说明高阶张量的类似计算还涉及哪些几何数据。

## 8.1　模素数约化与局部损失

设 $M$ 为非奇异的四阶矩阵，各项均为 $1$ 或 $-1$。将第一行从其余各行减去，可见 $8\mid\det M$。由 Hadamard 不等式，$|\det M|\le16$。因此 $|\det M|$ 只可能是 $8$ 或 $16$，$M$ 在每个奇素数处约化后仍然满秩。这个 [Hadamard 行列式问题](https://doi.org/10.1007/978-3-662-57265-8_7)的变式表明，实数域上的体积上界可以限制多个素数处的秩损失。

不过，只知道每个素数处的秩仍然不足以确定行列式。取

$$
T=\begin{pmatrix}3&1\\0&4\end{pmatrix},
\qquad
U=\begin{pmatrix}1&0\\0&6\end{pmatrix}.
$$

二者模 $2,3$ 的秩均为一，在其他素数处均为二，而行列式分别为 $12,6$。它们的区别来自因子二出现的重数。

设非零整数矩阵 $M$ 的有理秩为 $q$，Smith 标准形中的非零不变因子为 $d_1\mid\cdots\mid d_q$，均取正整数。对 $T$，交换两列后将第二行减去第一行的四倍，再用第一列消去右上角并变号，得不变因子 $1,12$。

**定义 8.1** 对素数 $p$ 和实数 $\lambda>0$，记

$$
s_p(\lambda)=\sum_{j=1}^q p^{-\lambda v_p(d_j)},
\qquad
L_p(\lambda)=\log\frac{q}{s_p(\lambda)}.
$$

当 $\lambda\to\infty$ 时，$s_p(\lambda)$ 趋于 $M$ 的模 $p$ 秩。取有限的 $\lambda$ 则仍能分辨不同的正赋值。例如 $\lambda=1$ 时，$T,U$ 在二处的 $s_2$ 分别为 $5/4,3/2$。

把矩阵的两个因子放在单位距离的两点。整数可逆行列变换在各素数处均可逆。按 [A15 定义 1.2 与定理 1.3](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026)，Smith 标准形的全局值为 $\log q$，局部值为 $\log s_p(\lambda)$。两者之差为 $L_p(\lambda)$。矩阵情形下局部值由直和法则唯一确定，无须再取期望。相应的同时比较为

$$
\sum_p L_p(\lambda)\le\lambda\log\|M\|_F,
\qquad
\|M\|_F^2=\sum_{i,j}m_{ij}^2.
$$

## 8.2　矩阵情形的强化估计

**命题 8.2** 记 $D=\prod_{j=1}^q d_j$，则

$$
\sum_p L_p(\lambda)\le\frac{\lambda}{q}\log D
\le\lambda\log\frac{\|M\|_F}{\sqrt q}.
$$

**证明。** 由算术平均与几何平均不等式，

$$
\frac{s_p(\lambda)}q\ge p^{-\lambda v_p(D)/q},
\qquad
\sum_p L_p(\lambda)\le\frac{\lambda}{q}\log D.
$$

第二个不等式使用 $\sum_p v_p(D)\log p=\log D$。非零求和项只有有限个。

取 $M$ 的任一非奇异 $q$ 阶子矩阵 $B$。所有 $q$ 阶子式的最大公因数等于 $D$。在 Smith 标准形上这直接成立，整数可逆行列变换把子式变为整数线性组合，逆变换给出反向整除。参见 [Stanley 综述的定理 2.1、2.4](https://arxiv.org/pdf/1602.00166#page=3)。若 $B$ 的列长为 $\ell_j$，则

$$
D\le|\det B|\le\prod_{j=1}^q\ell_j
\le\left(\frac{\sum_j\ell_j^2}{q}\right)^{q/2}
\le\left(\frac{\|M\|_F}{\sqrt q}\right)^q.
$$

取对数即得结论。$\square$

令 $L_p(0)=0$。对定义中的有限和求右导数，得到 [A15 推论 2.2 后的矩阵公式](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf#page=14)，

$$
L_p'(0+)=\frac{\log p}{q}\,v_p(D).
$$

若 $r_p$ 是模 $p$ 的秩，则恰有 $q-r_p$ 个不变因子被 $p$ 整除。因此

$$
\prod_p p^{q-r_p}\le D
\le\left(\frac{\|M\|_F}{\sqrt q}\right)^q.
$$

当每个不变因子均为无平方因子数时，左端取等。上面的例子中，$T$ 在素数二处的右导数为 $\log2$，$U$ 的仅为其一半。秩在约化中只记录正重数的个数，一阶变化则保留重数之和。

## 8.3　三个因子时的几何依赖

考虑加权对角张量

$$
V=e_1\otimes e_1\otimes e_1+8e_2\otimes e_2\otimes e_2.
$$

每个单点展平都有非零 Smith 因子 $1,8$。将三个点先放在线段的两个端点和中点上，线段长为一。再将中点移至单位正三角形的第三个顶点。任一展平矩阵均未改变。

设三点凸包半周长为 $W$。A15 的直和法则把两个局部值 $a,b$ 合成为 $W\log(e^{a/W}+e^{b/W})$。全局两项均取零，在二处取 $a=0,b=-3\lambda\log2$。相减得到

$$
L_{2,W}(\lambda)=W\log\frac{2}{1+2^{-3\lambda/W}}.
$$

当 $\lambda=1$ 时，线段与正三角形的结果分别为 $\log(16/9)$ 与 $\frac32\log(8/5)$。两者在零处的右导数相同，均为 $\frac32\log2$。有限尺度的局部损失能区别这两个配置，一阶导数却无法区别。这也表明，若只保留所有展平的 Smith 不变因子而丢弃几何位置，就无法恢复该有限尺度量。

## 8.4　一次素因子与连续整数

对于 $N\ge2$，令

$$
M_N=\begin{pmatrix}
N&1&0\\
1&N&0\\
0&0&N
\end{pmatrix},
\qquad
\det M_N=(N-1)N(N+1).
$$

矩阵中有单位元，二阶子式中有互素的 $N$ 和 $N^2-1$，故不变因子为 $1,1,N^3-N$。在任意使秩下降的素数处，秩都只下降一。由右导数公式，

$$
\frac{3L_p'(0+)}{\log p}=v_p(N^3-N).
$$

令 $P(t)=\prod_{v_p(t)=1}p$，空积取一。$N=8$ 时，$N^3-N=2^3\cdot3^2\cdot7$，故 $P(N^3-N)=7$。这里求的是恰出现一次的素因子的乘积，不能直接改成各个整数的 $P$ 值之积。例如 $P(8)P(9)P(10)=10$，而 $P(8\cdot9\cdot10)=5$。

**引用命题 8.3** [A14 定理 1.2(ii)](https://github.com/openai/math/tree/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026)给出下列下界，

$$
P(N^3-N)>\frac{N^\chi}{2345},
\qquad
\chi=\frac53-\sqrt{\frac52}>0.
$$

此处将该研究手稿中的估计作为前提。命题 8.2 控制的是总损失的上界，单由该上界和 $M_N$ 的构造不能推出这个下界。

**推论 8.4** 在命题 8.3 的前提下，有无穷多个奇素数 $p$ 满足 $p^2\nmid 2^{p-1}-1$。

**证明。** 取 $N=2^m$，$m\ge2$。$N$ 与 $N^2-1$ 互素且 $P(N)=1$，故

$$
P(4^m-1)>\frac{2^{m\chi}}{2345}.
$$

右端无界，而左端每个素因子只出现一次，所以必有无穷多个不同的素数出现。若 $v_p(4^m-1)=1$，令 $r$ 为二在模 $p$ 下的乘法阶。则 $r\mid2m$ 且 $r\mid p-1$，于是 $v_p(2^r-1)=1$。写 $p-1=hr$，则

$$
\frac{2^{p-1}-1}{2^r-1}
=1+2^r+\cdots+2^{(h-1)r}
\equiv h\not\equiv0\pmod p.
$$

最后一步由 $1\le h<p$ 得出。故 $v_p(2^{p-1}-1)=1$。$\square$

## 8.5　引用链及局部一阶条件

上述数论应用中的主要输入是命题 8.3。为明确使用算术张量几何的位置，现列出原文中的论证关系。

[A01 定理 5.8](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)给出适用于模比较的二维谱空间。[A02 引理 A.5 和定理 A.1](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026)据此构造平面泛函并在固定全虚数域上比较各处的量。A15 第 2 节进一步得到一组同时适用于非零代数整数张量与正尺度的概率分布。

A14 第 5.2 节式 (5.1) 引用 A15 定理 1.3。第 6.6 定理将总损失上界用于指定方向及频率区间。第 8 至 10 节比较局部一阶数据并构造线性形式，第 14 节证明射影逼近的谱不等式。把它用于连续整数时，A14 第 15.2 节式 (15.3) 选取满足下式的代数数，

$$
z^6-z^{-6}=2iN,
\qquad z^6=iN+\eta,
\qquad \eta^2=1-N^2.
$$

$N$ 的素因子可由 $z^{12}-1=2iNz^6$ 研究，$N-1,N+1$ 的素因子则出现在 $\eta^2=-(N-1)(N+1)$ 中。为说明一次重数的特殊性，设 $p>3$，$\eta^2=p^r c$，其中 $r>0$，$v_p(c)=0$。A14 式 (15.12) 中的一阶计算涉及

$$
2\eta b=rp^{r-1}c+p^r u.
$$

其中 $v_p(u)\ge0$，赋值按 $v_p(p)=1$ 归一化。由于 $v_p(2\eta)=r/2$，右端赋值至少为 $r-1$，故 $v_p(b)\ge r/2-1$。当 $r=1$ 时，右端第一项是单位而第二项被 $p$ 整除，因此 $v_p(b)=-1/2$。当 $r\ge2$ 时，$b$ 整。这一局部变化与前面对尺度参数 $\lambda$ 求导有不同的含义。

以上只说明重数界线的来源。完整证明还需处理二处与三处，并应用 A14 定理 3.5、15.3 及推论 15.14。若连续三个数均为强力数，则它们的积没有一次素因子，命题 8.3 仅推出 $N<2345^{1/\chi}$。A14 定理 1.1 的更强结论还依赖有限范围的计算。此处没有复核该项枚举。

## 8.6　习题

**习题 8.1** 证明 $L_p(\lambda)$ 是关于 $\lambda$ 的单调不减凹函数，并确定严格凹的条件。

**习题 8.2** 证明命题 8.2 的第一个不等式对某个 $\lambda>0$ 取等号，当且仅当全部非零不变因子相同。

## 8.7　习题解答

**解答 8.1** 记 $a_j=v_p(d_j)\log p$，令权重 $w_j=e^{-\lambda a_j}/\sum_i e^{-\lambda a_i}$。直接求导，$L_p'=\sum_j w_ja_j\ge0$，$L_p''=-\sum_j w_j(a_j-L_p')^2\le0$。只要存在两个不同的 $a_j$ 就严格凹。

**解答 8.2** 每个素数处算术平均与几何平均的差均非负。总和取等要求每个素数处全部 $v_p(d_j)$ 相同。由正整数的唯一分解，这恰等价于所有 $d_j$ 相等。
