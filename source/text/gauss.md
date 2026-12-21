# 二次互反律的格点证明与高斯和证明

## 二次剩余与乘法特征

设 $p,q$ 是不同的奇素数。考虑两个同余方程

$$
x^2\equiv q\pmod p,\qquad y^2\equiv p\pmod q.
$$

交换模数和被开方数可能改变方程的可解性。例如 $11\equiv 2^2\pmod7$，但模 $11$ 的非零平方只有以下五个，表中没有 $7$。

$$
\begin{array}{c|rrrrr}
x&1&2&3&4&5\\ \hline
x^2\bmod 11&1&4&9&5&3
\end{array}
$$

取 $7,29$ 时两个方程都有解，因为 $29\equiv1\pmod7$ 且 $6^2\equiv7\pmod{29}$。换成 $3,5$ 则都无解。二次互反律断言，只凭 $p,q$ 模 $4$ 的剩余类即可判定两个方程的可解性是否相同。我们将给出两种证明。第一种证明计算整点数的奇偶性，第二种证明研究有限傅里叶变换在二次特征上的作用。

记 $\mathbb F_p=\mathbb Z/p\mathbb Z$。整数 $x,y$ 在其中代表同一元素当且仅当 $p\mid x-y$。若 $p\nmid a$，则 $ai\equiv aj\pmod p$ 蕴含 $i\equiv j\pmod p$。于是乘以 $a$ 是有限集 $\mathbb F_p$ 的一个置换，特别地，$1$ 有唯一原像。由此得到非零元素的逆元，因而 $\mathbb F_p$ 是域。

在乘法群 $\mathbb F_p^\times$ 上，平方映射的每个非空纤维恰有两个元素。事实上，$x^2=y^2$ 可写成 $(x-y)(x+y)=0$，且非零的 $y$ 与 $-y$ 不同。于是平方映射的像是一个指数为二的子群，阶为

$$
h_p=\frac{p-1}{2}.
$$

此处的域假设不可略去。模 $15$ 时 $3\cdot1\equiv3\cdot6$ 却不能约去 $3$。方程 $x^2\equiv1\pmod{15}$ 有 $1,4,11,14$ 四个解，分别对应模 $3$ 与模 $5$ 两处独立的符号选择。

**定义 30.1（勒让德符号）** 称 $\mathbb F_p^\times$ 中的平方为模 $p$ 的二次剩余。对 $a\in\mathbb Z$ 定义

$$
\chi_p(a)=\left(\frac ap\right)=
\begin{cases}
0 & p\mid a,\\
1 & a\bmod p\text{ 为非零平方},\\
-1 & \text{其余情形}.
\end{cases}
$$

它只依赖于 $a$ 的剩余类，故也可看作 $\mathbb F_p$ 上的整数值函数。以下既要在域内作运算，又要比较整数符号。在奇特征下，$0,1,-1$ 的像两两不同，因而它们之间的同余可以提升为等式。

**命题 30.2（欧拉判别法）** 每个整数 $a$ 都满足

$$
a^{h_p}\equiv\chi_p(a)\pmod p.
$$

此外，对所有整数 $a,b$ 有

$$
\chi_p(ab)=\chi_p(a)\chi_p(b).
$$

**证明。** 先设 $p\nmid a$。将乘法置换 $x\mapsto ax$ 的所有非零像相乘，在 $\mathbb F_p$ 中得到

$$
a^{p-1}(p-1)!=(p-1)!.
$$

约去非零因子 $(p-1)!$ 即得费马小定理 $a^{p-1}=1$。从而 $a^{h_p}$ 只能等于 $\pm1$。当 $a=t^2$ 时，$a^{h_p}=t^{p-1}=1$。

为证明逆命题，注意域上的非零多项式至多有与次数相同个数的不同根。若 $F(c)=0$，由恒等式

$$
X^j-c^j=(X-c)
  \sum_{i=0}^{j-1}X^{j-1-i}c^i .
$$

可从 $F(X)=F(X)-F(c)$ 中提出因子 $X-c$。每个异于 $c$ 的根仍是商的根，对次数归纳即证。将此界用于 $X^{h_p}-1$，已有的 $h_p$ 个非零平方便给出全部根。若 $p\mid a$，判别法中的同余式两端同为零。最后对 $ab$ 用判别法，再将模 $p$ 的同余提升为整数等式，即得乘法性。$\square$

限制到 $\mathbb F_p^\times$ 上，$\chi_p$ 是取值于 $\{1,-1\}$ 的群同态，称为二次特征。核正是平方子群。模 $7$ 的例子中，平方子群为 $\{1,2,4\}$，将它乘以 $3$ 得另一陪集 $\{3,6,5\}$，再乘以 $3$ 就回到平方子群。一般地，任一非平方元的乘法作用都交换这两个陪集。

令 $a=-1$ 得第一补充律

$$
\chi_p(-1)=(-1)^{h_p}.
$$

故 $-1$ 在 $\mathbb F_p$ 中有平方根恰当 $p\equiv1\pmod4$。这给出了第 5 章两平方和论证中同余方程 $u^2+1\equiv0\pmod p$ 的可解条件。

## 高斯引理与第二补充律

在商群 $\mathbb F_p^\times/\{1,-1\}$ 的每个陪集中选一个代表。乘以 $a$ 诱导陪集的置换，而在代表元上还需指定符号。高斯引理说明这些符号的乘积与具体选择无关。先取最小正代表 $1,\ldots,h_p$。

**引理 30.3（高斯引理）** 设 $p\nmid a$。对 $1\le i\le h_p$ 写

$$
ai\equiv s_i t_i\pmod p,\qquad
s_i\in\{1,-1\},\quad 1\le t_i\le h_p .
$$

则 $i\mapsto t_i$ 是置换。若 $N=\#\{i:s_i=-1\}$，则 $\chi_p(a)=(-1)^N$。

**证明。** 因为 $\pm1,\ldots,\pm h_p$ 恰给出所有非零类，上述表达唯一。若 $t_i=t_j$，约去 $a$ 得 $i\equiv\pm j\pmod p$。因 $2\le i+j\le p-1$，负号不可能出现，故 $i=j$。由单射性即得置换。遍乘同余式，约去 $h_p!$ 并应用命题 30.2，得到

$$
\begin{aligned}
a^{h_p}h_p!&\equiv
  \left(\prod_{i=1}^{h_p}s_i\right)h_p!\pmod p,\\
\chi_p(a)&=\prod_{i=1}^{h_p}s_i=(-1)^N .
\end{aligned}
$$

若改用其他代表，只需将证明中的 $h_p!$ 换成这些代表的乘积。$\square$

设 $r_i$ 为 $ai$ 的最小正剩余，则 $s_i=-1$ 恰当 $r_i>p/2$。例如 $p=7,a=11$ 时，最小正剩余依次为 $4,1,5$，化成绝对值最小的剩余为 $-3,1,-2$，故 $\chi_7(11)=1$。交换两素数后有

$$
\begin{array}{c|rrrrr}
i&1&2&3&4&5\\ \hline
7i\bmod 11&7&3&10&6&2\\
s_it_i&-4&3&-1&-5&2
\end{array}
$$

此时 $N=3$，故 $\chi_{11}(7)=-1$。

**推论 30.4（第二补充律）** 对奇素数 $p$ 有

$$
\chi_p(2)=(-1)^{(p^2-1)/8}.
$$

**证明。** 取 $a=2$。因为 $2i\le p-1$，最小正剩余就是 $2i$，所以 $s_i=-1$ 等价于 $i>p/4$。因而

$$
N=h_p-\left\lfloor\frac p4\right\rfloor.
$$

其中 $\lfloor x\rfloor$ 表示不超过 $x$ 的最大整数。令 $p=8k+r$，逐项计算得

| $r$ | $h_p$ | $\lfloor p/4\rfloor$ | $N$ | $\chi_p(2)$ |
|---|---|---|---|---|
| $1$ | $4k$ | $2k$ | $2k$ | $1$ |
| $3$ | $4k+1$ | $2k$ | $2k+1$ | $-1$ |
| $5$ | $4k+2$ | $2k+1$ | $2k+1$ | $-1$ |
| $7$ | $4k+3$ | $2k+1$ | $2k+2$ | $1$ |

相邻偶数 $p-1,p+1$ 中有一个被 $4$ 整除，故 $(p^2-1)/8$ 是整数。又有

$$
\frac{p^2-1}{8}=8k^2+2kr+\frac{r^2-1}{8}.
$$

末项按表中次序分别为 $0,1,3,6$，与 $N$ 同奇偶。结论由高斯引理得到。$\square$

两条补充律分别涉及模 $4$ 与模 $8$ 的同余条件。第 32 章将说明，二者恰好出现在有理数域的二进局部计算中。

## 取整和及互反律

对奇数 $q$，高斯引理中的负号个数可以用欧几里得除法中的商来计算。这一步将乘法置换的符号问题化为直线一侧的格点计数问题。

**引理 30.5（爱森斯坦引理）** 设 $q$ 是与奇素数 $p$ 互素的正奇数。则

$$
\chi_p(q)=(-1)^{M_{p,q}},\qquad
M_{p,q}=\sum_{i=1}^{h_p}\left\lfloor\frac{qi}{p}\right\rfloor.
$$

**证明。** 取 $a=q$ 并沿用引理 30.3 的记号。令

$$
qi=p m_i+r_i,\qquad
m_i=\left\lfloor\frac{qi}{p}\right\rfloor,
\qquad 1\le r_i<p.
$$

若 $s_i=1$，则 $r_i=t_i$。若 $s_i=-1$，则 $r_i-t_i=p-2t_i$ 为奇数。因此

$$
\sum_i r_i\equiv \sum_i t_i+N
=\sum_i i+N\pmod2.
$$

在除法等式两端分别求和。利用 $p,q$ 都是奇数，得到

$$
\begin{aligned}
\sum_i i
&\equiv\sum_i qi\\
&\equiv\sum_i m_i+\sum_i i+N\pmod2.
\end{aligned}
$$

消去 $\sum_i i$ 得 $M_{p,q}\equiv N\pmod2$，结论随即成立。$\square$

这里通常没有整数等式 $M_{p,q}=N$。例如 $p=7,q=11$ 给出 $M_{7,11}=1+3+4=8$，而 $N=2$。奇偶性本身也依赖于 $q$ 为奇数。当 $p=3,q=2$ 时，取整和等于零，唯一的剩余却超过半模数。这也说明第二补充律需要独立计算。

**定理 30.6（二次互反律）** 设 $p,q$ 是两个不同的奇素数。则

$$
\boxed{\chi_p(q)\chi_q(p)=(-1)^{h_p h_q}}.
$$

**证明。** 取矩形内的整数点集

$$
D=\{(i,j)\in\mathbb Z^2:1\le i\le h_p,\ 1\le j\le h_q\}.
$$

直线 $py=qx$ 不经过 $D$ 中的点，否则 $pj=qi$ 推出 $p\mid i$，与 $0<i<p$ 矛盾。

<!-- FIG:lattice -->

固定横坐标 $i$，直线下方的点对应于 $1\le j<qi/p$。由于 $qi/p<q/2<h_q+1$，其数目恰为 $\lfloor qi/p\rfloor$。固定纵坐标 $j$，直线上方的点满足 $1\le i<pj/q$，同理恰有 $\lfloor pj/q\rfloor$ 个。两个不交子集穷尽 $D$，所以

$$
M_{p,q}+M_{q,p}=h_p h_q .
$$

两边作为 $-1$ 的指数，应用引理 30.5 即得所求。$\square$

因此，只有当 $p,q$ 都模 $4$ 余 $3$ 时，章首两方程才恰有一个可解。此证明可参照 [Reed College 第八讲第七节](https://people.reed.edu/~jerry/361/lectures/lec08.pdf#page=11)。

例如 $p=7,q=11$ 时，下图中实心点位于直线下方，空心点位于上方。

$$
\begin{array}{c|ccc}
5&\circ&\circ&\circ\\
4&\circ&\circ&\bullet\\
3&\circ&\bullet&\bullet\\
2&\circ&\bullet&\bullet\\
1&\bullet&\bullet&\bullet\\ \hline
 &1&2&3
\end{array}
$$

实心点按列计数为 $1,3,4$，空心点由下至上按行计数为 $0,1,1,2,3$。它们分别给出 $M_{7,11}=8$ 与 $M_{11,7}=7$，其和是矩形的总点数 $15$。互反律的符号只依赖于这个总数的奇偶性，两项各自的数值则还能区分究竟哪一个同余方程有解。

## 商环上的傅里叶变换

第 4 章曾用加法特征对角化有限群的卷积。在 $\mathbb F_p$ 上，二次特征根据乘法变换，傅里叶核则根据加法变换。二者相乘再求和得到的高斯和，其平方可以用傅里叶反演计算。同时在特征 $q$ 中取 $q$ 次幂又能产生因子 $\chi_p(q)$。比较这两个运算将给出互反律的另一个证明。

系数域 $\mathbb F_q$ 未必含有非平凡的 $p$ 次单位根。例如 $p=3,q=5$ 时，若 $\zeta^3=1$，又由费马小定理有 $\zeta^4=1$，必有 $\zeta=1$。此时常值核作用于 $\chi_p$ 的结果恒为零。为此取商环

$$
R=\mathbb F_q[T]/(1+T+\cdots+T^{p-1}).
$$

记 $T$ 的像为 $\zeta$。模去首一多项式后每个元素都有次数小于 $p-1$ 的唯一代表，特别地，常数映射 $\mathbb F_q\to R$ 为单射。由定义关系及其与 $\zeta-1$ 的乘积有

$$
\sum_{x=0}^{p-1}\zeta^x=0,\qquad \zeta^p=1.
$$

于是 $x\mapsto\zeta^x$ 是从 $\mathbb F_p$ 的加法群到 $R^\times$ 的同态。以下计算不要求定义商环的多项式不可约，因而约分时必须先验证所约元素可逆。

**定义 30.7（二次高斯和）** 对 $t\in\mathbb F_p$，在 $R$ 中定义

$$
G(t)=\sum_{x\in\mathbb F_p}\chi_p(x)\zeta^{tx},
\qquad g=G(1).
$$

指数按模 $p$ 解释，整数系数经 $\mathbb F_q$ 映入 $R$。令 $F=(\zeta^{tx})_{t,x\in\mathbb F_p}$，并将 $\chi_p$ 视作列向量。

**命题 30.8** 有 $F\chi_p=g\chi_p$。记 $p^\ast=(-1)^{h_p}p$，则 $g^2=p^\ast$，特别地 $g\in R^\times$。

**证明。** 平方与非平方的个数相等，故 $G(0)=0$。若 $t\ne0$，换元 $u=tx$，并用 $\chi_p(t^{-1})=\chi_p(t)$，得到

$$
\begin{aligned}
G(t)&=\sum_u\chi_p(t^{-1}u)\zeta^u\\
&=\chi_p(t)g .
\end{aligned}
$$

这就证明了第一个等式。复合两次傅里叶变换，有

$$
(F^2)_{s,x}=\sum_t \zeta^{t(s+x)}
=\begin{cases}
p & s+x=0\text{ 于 }\mathbb F_p,\\
0 & \text{其余情形}.
\end{cases}
$$

当 $s+x\ne0$ 时，$t(s+x)$ 取遍全部剩余类，故上式第二行直接来自 $\sum_x\zeta^x=0$，无需除以 $\zeta^{s+x}-1$。于是 $F^2$ 是反射 $x\mapsto-x$ 对应矩阵的 $p$ 倍。计算 $F^2\chi_p=g^2\chi_p$ 在 $s=1$ 处的分量，得到

$$
g^2=p\chi_p(-1)=(-1)^{h_p}p.
$$

由于 $p\ne q$，常数 $p^\ast$ 在 $\mathbb F_q$ 中可逆。因此 $g^{-1}=g/p^\ast$。$\square$

## 弗罗贝尼乌斯作用与互反律的第二个证明

**定理 30.6 的另一证明。** 特征 $q$ 的交换环上，$u\mapsto u^q$ 是环自同态，称为弗罗贝尼乌斯映射。它保持乘法，也保持加法，因为对 $0<j<q$ 有 $q\mid\binom qj$，故

$$
(u+v)^q=u^q+v^q.
$$

它逐点固定素域 $\mathbb F_q$。对 $g$ 逐项施行这一映射即得

$$
g^q=\sum_x\chi_p(x)\zeta^{qx}
=G(q)=\chi_p(q)g.
$$

由命题 30.8 可约去 $g$。所得 $g^{q-1}$ 正是 $(g^2)^{h_q}$，故在 $R$ 中有

$$
\begin{aligned}
\chi_p(q)&=g^{q-1}=(p^\ast)^{h_q}\\
&=\chi_q(p^\ast)=(-1)^{h_p h_q}\chi_q(p).
\end{aligned}
$$

第二行对常数 $p^\ast$ 用了模 $q$ 的欧拉判别法及第一补充律。首尾两个元素都是 $\pm1$ 的像，因而上述等式在整数中也成立。乘以 $\chi_q(p)$ 即得二次互反律。$\square$

改在含有本原 $p$ 次单位根的有限扩域中计算，可参看 [MIT 的有限域二次互反律讲义](https://web.mit.edu/allenees/www/documents/notes/QuadraticReciprocityLawinFiniteFields.pdf#page=3)。商环的好处是可以同时处理分圆多项式的所有不可约因子。

**例 30.9** 取 $p=3,q=5$。关系 $\zeta^2=-1-\zeta$ 给出

$$
g=\zeta-\zeta^2=1+2\zeta,\qquad
g^2=1+4\zeta+4\zeta^2=-3.
$$

一方面 $g^4=9=-1$ 于 $\mathbb F_5$。另一方面，五次幂交换 $\zeta,\zeta^2$，所以 $g^5=-g$。由此得到 $\chi_3(5)=-1$。由于 $\chi_5(3)=-1$，互反律中的乘积为 $1$。

格点证明用到了剩余类的次序，高斯和证明用到了反射在二次特征上的作用。后一证明尤其要求两次变换中间的指标按同一个约定识别。若在两次变换之间插入任意置换，复合便成为 $FPF$，不能再直接使用反射公式。第 31 章将以置换的行列式为例，研究改变张量各因子的基对这种符号信息的影响。

## 习题

**习题 30.1** 设 $a$ 是与奇素数 $p$ 互素的正整数。去掉引理 30.5 中的奇数假设，求 $M_{p,a}$ 与 $N$ 之差模 $2$ 的值，并据此重新证明第二补充律。

**习题 30.2** 在整数中求出每个 $s\in\mathbb F_p$ 对应的相关和

$$
C(s)=\sum_{x\in\mathbb F_p}\chi_p(x)\chi_p(x+s).
$$

再在本章的商环中计算 $\sum_s C(s)\zeta^s$，与命题 30.8 比较。

## 习题解答

**解答 30.1** 记 $S=\sum_{i=1}^{h_p}i=h_p(h_p+1)/2$。对除法等式求和，仍有 $\sum_i r_i\equiv S+N\pmod2$。因而

$$
aS\equiv M_{p,a}+S+N\pmod2,\qquad
M_{p,a}-N\equiv(a-1)S\pmod2.
$$

取 $a=2$ 时每一项 $\lfloor 2i/p\rfloor$ 均为零，故 $N\equiv S=(p^2-1)/8\pmod2$。高斯引理给出所求。

**解答 30.2** 当 $s=0$ 时，除 $x=0$ 外每项均为一，故 $C(0)=p-1$。若 $s\ne0$，略去零项 $x=-s$。映射 $x\mapsto x/(x+s)$ 将余下的集合双射到 $\mathbb F_p\setminus\{1\}$，逆映射为 $t\mapsto st/(1-t)$。于是

$$
C(s)=\sum_{t\ne1}\chi_p(t)=-1.
$$

从而 $\sum_s C(s)\zeta^s=p-1-\sum_{s\ne0}\zeta^s=p$。另一方面，换元 $y=x+s$ 可把该和分解为 $G(1)G(-1)=\chi_p(-1)g^2$，与命题 30.8 一致。
