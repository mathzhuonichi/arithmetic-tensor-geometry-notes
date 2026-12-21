# 置换的行列式与二元线性映射的谱上确界

## 剩余类的三种排列

设 $p,q$ 为不同的奇素数。对集合 $\{0,\ldots,pq-1\}$ 有三种自然的双指标表示。前两种来自带余除法，分别按照行优先和列优先的顺序排列。以 $p=3,q=5$ 为例，

$$
R=\begin{pmatrix}
0&1&2&3&4\\
5&6&7&8&9\\
10&11&12&13&14
\end{pmatrix},
\qquad
C=\begin{pmatrix}
0&3&6&9&12\\
1&4&7&10&13\\
2&5&8&11&14
\end{pmatrix}.
$$

第三种表示由中国剩余定理给出。规定位置 $(i,j)$ 上的数同时模 $3$ 余 $i$、模 $5$ 余 $j$。它是 $10i+6j$ 模 $15$ 的最小非负剩余，因此

$$
D=\begin{pmatrix}
0&6&12&3&9\\
10&1&7&13&4\\
5&11&2&8&14
\end{pmatrix}.
$$

例如 $8$ 在 $R,D,C$ 中的位置依次为 $(1,3),(2,3),(2,2)$。从 $R$ 改为 $D$ 时列指标保持不变，从 $C$ 改为 $D$ 时行指标保持不变。因而行优先与列优先之间的置换可以分解为一族列内置换和一族行内置换的复合。这给出了佐洛塔廖夫证明二次互反律的方法，见 [Serge Yagunov 的文章第 121 至 123 页](https://mathsoc.pdmi.ras.ru/history/spbmathdiscoveries_c.pdf#page=122)。

本章先在行列式线上计算三种排列间的符号，再研究该符号与平面谱值的关系。计算的关键在于区分两类坐标变换。一个自同态两端同时采用同一组新基时行列式不变，两个因子独立换基则可以改变符号。后者正是张量限制中允许的操作。

## 置换符号与顶次外幂

设 $\sigma$ 是 $\{1,\ldots,n\}$ 上的置换。记 $N(\sigma)$ 为满足 $i<j$ 且 $\sigma(i)>\sigma(j)$ 的指标对数，并令 $\operatorname{sgn}(\sigma)=(-1)^{N(\sigma)}$。

**引理 31.1** 对任意两个置换有

$$
\operatorname{sgn}(\sigma\tau)
=\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau).
$$

这里 $\sigma\tau$ 表示先施行 $\tau$，再施行 $\sigma$。

**证明。** 交换排列中相邻两项，只改变这两项之间的相对顺序，因而符号反转。交换距离为 $d$ 的两项，可以先将左项向右移动 $d$ 步，再将原右项向左移动 $d-1$ 步，中间各项复原。总共施行了 $2d-1$ 次相邻对换，故任意对换都改变符号。

每个置换均能分解为对换的乘积。事实上，若排列尚未递增，必有相邻的逆序对，交换它们使逆序数恰减一，有限次后得到恒等排列。若 $\tau$ 是 $k$ 个对换的积，从恒等排列与 $\sigma$ 分别出发，右乘这 $k$ 个对换都使符号改变 $k$ 次。于是 $\operatorname{sgn}(\tau)=(-1)^k$，所求乘法公式随之成立。$\square$

特别地，$\sigma^{-1}$ 与 $\sigma$ 同号，$\rho\sigma\rho^{-1}$ 与 $\sigma$ 同号。后一性质使任意有限集上的置换符号都有定义。

设 $V$ 是 $n$ 维有理向量空间，有序基为 $e_1,\ldots,e_n$。在 $V^{\otimes n}$ 中，令 $J$ 为所有至少有两个因子相同的纯张量所张成的子空间。定义顶次外幂

$$
\bigwedge^nV=V^{\otimes n}/J,
$$

并将纯张量的像记作 $v_1\wedge\cdots\wedge v_n$。固定其余位置，在两个指定位置同时代入 $u+v$，由多线性展开得到

$$
0=A(u,u)+A(u,v)+A(v,u)+A(v,v).
$$

其中 $A$ 表示这两个位置决定的双线性映射。首末项为零，故交换任意两个位置都会使外积变号。

**命题 31.2** 顶次外幂是一维向量空间，称为行列式线。它的一组基由以下单个向量给出。

$$
\omega=e_1\wedge\cdots\wedge e_n
$$

**证明。** 将各向量沿基展开。重复的基指标使外积为零，余项各为 $\omega$ 的正负一倍。为证 $\omega\ne0$，在 $V^{\otimes n}$ 的标准基上定义线性泛函。若基指标重复，取值零。若基指标为 $\sigma(1),\ldots,\sigma(n)$，取值 $\operatorname{sgn}(\sigma)$。对有两个因子相同的纯张量作展开，这两个位置指标相同的项取值零，指标不同的项在交换两指标后系数相同而符号相反，故总和为零。于是此泛函在 $J$ 上消失，在商空间上取 $\omega$ 为一。$\square$

对线性自映射 $T$，映射 $T^{\otimes n}$ 保持 $J$，可诱导行列式线的自映射。其标量定义为 $\det T$，即

$$
Te_1\wedge\cdots\wedge Te_n=(\det T)\omega .
$$

由复合的相容性有 $\det(TU)=\det T\det U$。置换矩阵按 $P_\sigma e_j=e_{\sigma(j)}$ 定义，因此

$$
\det P_\sigma=\operatorname{sgn}(\sigma).
$$

若线性映射的源与靶是两个不同的等维空间，顶次外幂给出的是两条行列式线之间的映射。须先在两端指定基才能取相应矩阵的行列式。还应注意，特征为二时 $\pm1$ 在域中相同，不能从二元置换矩阵的行列式判定原置换的奇偶性。

## 有限域上的仿射置换

**引理 31.3（佐洛塔廖夫引理）** 设 $p$ 是奇素数，$a\in\mathbb F_p^\times$。记 $M_{a,p}(x)=ax$ 为 $\mathbb F_p$ 上的置换。则

$$
\det P_{M_{a,p}}=\chi_p(a).
$$

任意仿射置换 $x\mapsto ax+c$ 的符号也等于 $\chi_p(a)$。

**证明。** $M_{a,p}$ 固定零，并置换以下各对元素。

$$
(1,-1),(2,-2),\ldots,(h_p,-h_p).
$$

先按照像所在的对重新排列各对，同时保持对内的顺序。交换任意两对需要两个对换，故此步的符号为正。再将必要的各对内部倒序。按引理 30.3，倒序数正是高斯引理的 $N$，因此总符号为 $\chi_p(a)$。平移 $x\mapsto x+1$ 是一个长度为 $p$ 的循环，符号为 $(-1)^{p-1}=1$。任意平移是它的幂，故不改变结论。$\square$

另有一个只用欧拉判别法的证明。取范德蒙德乘积

$$
V=\prod_{0\le i<j<p}(j-i).
$$

它在 $\mathbb F_p$ 中非零。交换有序序列中相邻两项，只有这两项之间的差变号，涉及其余项的因子两两交换。于是将序列换成 $0,a,\ldots,(p-1)a$，乘积变为 $\operatorname{sgn}(M_{a,p})V$。另一方面，每个因子都乘以 $a$。约去 $V$ 得

$$
\operatorname{sgn}(M_{a,p})
\equiv a^{\binom p2}=(a^{h_p})^p
\equiv \chi_p(a)\pmod p.
$$

同余式两端均为整数符号，故相等。这里计算的是置换整组元素的符号，域上乘以 $a$ 作为一维线性映射的行列式则为 $a$。

## 张量因子的交换与中国剩余定理

对有限集 $S$，记 $\mathbb Q[S]$ 为以 $S$ 为基的自由向量空间。有自然同构

$$
\begin{aligned}
\mathbb Q[S\times T]&\longrightarrow
   \mathbb Q[S]\otimes\mathbb Q[T],\\
e_{(s,t)}&\longmapsto e_s\otimes e_t .
\end{aligned}
$$

中国剩余定理给出集合的双射，且保持剩余环的加法与乘法。经上述自由向量空间构造，有

$$
\mathbb Q[\mathbb Z/pq\mathbb Z]
\simeq\mathbb Q[\mathbb F_p]\otimes_{\mathbb Q}\mathbb Q[\mathbb F_q],
\qquad e_t\longmapsto e_{t\bmod p}\otimes f_{t\bmod q}.
$$

这个构造须与直接对剩余模取张量积区别开来。事实上，

$$
(\mathbb Z/p\mathbb Z)\otimes_{\mathbb Z}
(\mathbb Z/q\mathbb Z)
$$

是零模。其任意纯张量同时被 $p$ 和 $q$ 消去，取 $sp+tq=1$ 即知该纯张量为零。

令 $U=\mathbb Q[\mathbb F_p]$，$V=\mathbb Q[\mathbb F_q]$。用从零开始的最小非负剩余为基排序。在源与靶都取各自的字典序，考察交换同构

$$
\begin{aligned}
\tau:U\otimes V&\longrightarrow V\otimes U,\\
e_i\otimes f_j&\longmapsto f_j\otimes e_i .
\end{aligned}
$$

**命题 31.4** 上述有序基下，交换矩阵的行列式为

$$
\begin{aligned}
\det[\tau]&=(-1)^{\binom p2\binom q2}\\
&=(-1)^{h_p h_q}.
\end{aligned}
$$

**证明。** 两个位置在两种字典序中先后相反，恰当它们的行指标和列指标严格反向排列。选定两行两列后，右上与左下两个位置构成唯一这样的逆序对。故逆序数为 $\binom p2\binom q2$。又 $\binom p2=ph_p$，$\binom q2=qh_q$，而 $pq$ 为奇数，即得第二个等号。$\square$

例如 $3$ 行 $5$ 列有 $30$ 对逆序，$3$ 行 $7$ 列有 $63$ 对。单个基向量的交换不带额外符号，符号来自全体 $pq$ 个基向量在顶次外幂上的排列。

**定理 31.5（互反律的置换证明）** 设 $p,q$ 是不同奇素数，取位置集 $\mathbb F_p\times\mathbb F_q$ 与整数集 $\{0,\ldots,pq-1\}$ 间的三个双射

$$
\begin{aligned}
L_R(i,j)&=qi+j,\\
L_C(i,j)&=i+pj,\\
L_D(i,j)&\equiv i\pmod p,\\
L_D(i,j)&\equiv j\pmod q.
\end{aligned}
$$

前两式的 $i,j$ 取最小非负代表。则

$$
\operatorname{sgn}(L_C^{-1}L_R)
=\chi_q(p)\chi_p(q)=(-1)^{h_ph_q}.
$$

**证明。** 前两个双射的逆由带余除法给出。后两个同余条件唯一确定 $L_D(i,j)$，因为模 $p,q$ 同时相等的两个值相差 $pq$ 的倍数，而两集合等势。定义位置集的置换

$$
\begin{aligned}
A_R&=L_D^{-1}L_R, & A_R(i,j)&=(qi+j\bmod p,j),\\
A_C&=L_D^{-1}L_C, & A_C(i,j)&=(i,i+pj\bmod q).
\end{aligned}
$$

固定列 $j$ 后，$A_R$ 是斜率为 $q$ 的仿射映射。各列支集互不相交，应用引理 31.3 得

$$
\det P_{A_R}=\chi_p(q)^q=\chi_p(q).
$$

同理 $A_C$ 在每一行内的符号是 $\chi_q(p)$，于是 $\det P_{A_C}=\chi_q(p)^p=\chi_q(p)$。由两个置换的定义，

$$
L_C^{-1}L_R=A_C^{-1}A_R.
$$

左端把行优先顺序中的第 $t$ 个位置送到列优先顺序中的第 $t$ 个位置。用行优先的顺序给位置集编号，其矩阵是 $[\tau]$ 的逆。右端行列式是两个仿射置换族符号的乘积。应用命题 31.4 得

$$
\boxed{(-1)^{h_p h_q}=\chi_q(p)\chi_p(q)}.
$$

$\square$

在章首的例子中，模 $3$ 乘以 $5$ 交换两个非零元，模 $5$ 乘以 $3$ 给出循环 $(1\,3\,4\,2)$，两者皆为奇置换。五列与三行各给一个负号，乘积为正，恰与 $30$ 对逆序相符。

## 独立换基下的符号损失

考察两点 $A,B$ 相距一的二阶张量

$$
T_\sigma=\sum_{i=1}^n e_i\otimes e_{\sigma(i)} .
$$

在 $B$ 处施行 $P_{\sigma^{-1}}$ 即得对角张量 $D_{AB}(n)$，逆变换也只需在 $B$ 处施行。于是按定义 3.3 的距离归一化，所有 $T_\sigma$ 的对数谱值同为 $\log_2 n$。在 [A15 定义 1.1 和 1.2](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) 的有限地方，映射还要满足整性，而置换矩阵及其逆均为整矩阵。按该文自然对数的约定，相应数值同为 $\ln n$。

例如

$$
I=\begin{pmatrix}1&0\\0&1\end{pmatrix},
\qquad
J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

有相反的行列式，却可由交换两列互相得到。二者的转置乘自身均为 $I$，故奇异值也相同。这是通常置换矩阵中最小的反例。若允许带符号置换，则一阶矩阵 $(1)$ 与 $(-1)$ 已足够。即便先取顶次外幂，再取各地方的绝对值，$\lvert1\rvert_v=\lvert-1\rvert_v=1$ 仍使两者无法区分。因此任何只依赖于上述谱值或绝对值的函数都不能恢复符号。

若另给一个源与靶之间的同一识别，就可比较 $I$ 和 $P_\sigma$。例如 $I-I$ 的秩为零，而 $I-J$ 的秩为一。以下把这个识别写入一个三阶张量，使秩能够从谱值中确定。

## 二元线性映射对应的三阶张量

**定义 31.6** 设 $f$ 是二元线性映射。在三个点 $A,B,C$ 上定义整数张量

$$
\begin{aligned}
f&:\mathbb F_2^n\longrightarrow\mathbb F_2^m,\\
B(f)&=\sum_{x\in\mathbb F_2^n}
 e_x\otimes e_x\otimes e_{f(x)} .
\end{aligned}
$$

三处的基分别由 $\mathbb F_2^n,\mathbb F_2^n,\mathbb F_2^m$ 标记。最后一个空间保留所有 $2^m$ 个坐标，即使有些指标不在像中。若 $m=0$，则只有空向量一个指标。二元域用于计算下标，张量系数取普通整数，取谱值时可延拓到复数。

例如在 $\mathbb F_2^2$ 上取 $f=I-J$，则 $f(a,b)=(a+b,a+b)$。对应的坐标为

| $A$ 处的指标 | $B$ 处的指标 | $Jx$ | $C$ 处的指标 |
|---|---|---|---|
| $00$ | $00$ | $00$ | $00$ |
| $01$ | $01$ | $10$ | $11$ |
| $10$ | $10$ | $01$ | $11$ |
| $11$ | $11$ | $11$ | $00$ |

第三列用于计算 $f(x)$，张量只取其余三列。对 $A,B$ 的指标同时施行 $(a,b)\mapsto(a+b,b)$，对 $C$ 的指标施行 $(u,v)\mapsto(u,u+v)$。这些都是双射。变换后，第一位由三点共享，第二位由 $A,B$ 共享，而 $C$ 的第二位恒为零。

**命题 31.7（标准形）** 设 $r=\operatorname{rank}_{\mathbb F_2}f$。分别置换三处的基，即可把 $B(f)$ 化为

$$
D_{ABC}(2)^{\otimes r}
 \otimes D_{AB}(2)^{\otimes(n-r)}
 \otimes e_{0^{m-r}}^{(C)} .
$$

若三点构成边长为一的正三角形，则对 [A01 定理 1.1](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) 所用的每个普通平面谱系统，其对数谱值 $H$ 都满足

$$
H(B(f))=n+\frac r2 .
$$

**证明。** 取 $\operatorname{im}f$ 的基 $w_1,\ldots,w_r$，选 $v_i$ 使 $f(v_i)=w_i$。再取 $\ker f$ 的基 $u_1,\ldots,u_s$。每次添加一个独立基向量，已有的线性组合与它们加上新向量所得集合互不相交，故像和核分别有 $2^r,2^s$ 个向量。对任意 $x$，先沿 $w_i$ 展开 $f(x)$，再从 $x$ 减去相应的 $v_i$ 的线性组合，余项属于核。于是有唯一分解

$$
x=\sum_{i=1}^r a_i v_i+\sum_{j=1}^s b_j u_j .
$$

唯一性由取像后各 $a_i$ 唯一、余项中各 $b_j$ 唯一得到，故 $r+s=n$。在 $A,B$ 处将 $x$ 的指标换成 $(a,b)$，在 $C$ 处把 $w_i$ 扩充为陪域的基，使像的指标为 $(a,0^{m-r})$。分别对 $a,b$ 的各坐标独立求和，即得标准形。

常值因子可用局部线性映射添入或删去。根据定理 3.4 的共享指标公式，三点共享一位的对数谱值为其凸包半周长 $3/2$，两点共享一位的对数谱值为距离 $1$。由张量积的对数可加性，总和为 $3r/2+n-r=n+r/2$。$\square$

例如 $f=I-J$ 时对数谱值为 $5/2$，零映射时为 $2$。更一般地，若 $A,B$ 的距离为 $d$，三点凸包半周长为 $W$，同一证明给出

$$
dn+(W-d)r .
$$

当 $C$ 落在线段 $AB$ 上时 $W=d$，谱值与秩无关。若 $C$ 在线段外，哪怕三点共线，也有 $W>d$，从而谱值唯一确定秩。

## 整除误差与范数误差下的渐近下界

对精确的 $B(f)$，按 $C\mid AB$ 作矩阵展开，非零行的支集两两不交，共有 $2^r$ 行，矩阵秩便等于 $2^r$。添加误差后，支集条件一般不再成立。以下给出允许同时出现两类误差时仍然能确定 $r$ 的极值公式。

**定义 31.8** 三点固定为单位正三角形的顶点。按定义 3.3 取复数域上的普通平面谱系统，令 $\mathcal P$ 表示 A01 定理 1.1 所用的对数谱值的逐点上确界，并取 $\mathcal P(0)=-\infty$。对非零整数张量 $T$，考虑所有满足下列条件的分解序列

$$
\begin{aligned}
T^{\otimes k}&=Z_k+G_k+L_k,\\
Z_k&\in 2^{-b_k}\mathbb Z\quad\text{逐项},\\
G_k&\in 2^{q_k}\mathbb Z\quad\text{逐项}.
\end{aligned}
$$

其中 $b_k\ge0,q_k\ge1$ 为整数，$L_k$ 为实张量，且

$$
\frac{b_k}{q_k}\longrightarrow0,\qquad
\frac{\|L_k\|_F}{\|T\|_F^k}\longrightarrow0 .
$$

这里 $\|\cdot\|_F$ 是系数的平方和开方。$G_k$ 是整除误差，大小不受限制。$L_k$ 是范数误差，无需满足整除条件。定义渐近谱代价

$$
\mathscr C(T)=\inf\left\{
 \liminf_{k\to\infty}\frac{\mathcal P(Z_k)}k
 \right\},
$$

下确界遍历上述分解序列。若 $T$ 的所有坐标均为偶数，取 $q_k=1$、$G_k=T^{\otimes k}$ 和 $Z_k=L_k=0$ 即得 $\mathscr C(T)=-\infty$。下文所用的 $B(f)$ 含有等于一的坐标，推论 31.9 将给出有限的极值。精确分解 $Z_k=T^{\otimes k}$、$G_k=L_k=0$ 总是可取。定义只用谱上确界，若要证明某个具体的网络构造也达到此上界，还需另行构造网络。

**推论 31.9（由 A01 的算术估计推出）** 在 A01 定理 1.1 的假设下，定义 31.6 中的任意二元线性映射都满足

$$
\boxed{\mathscr C(B(f))=n+\frac12
  \operatorname{rank}_{\mathbb F_2} f}.
$$

**证明。** 精确分解给出上界。由命题 31.7，每个 $H$ 在 $B(f)^{\otimes k}$ 上的值都等于 $k(n+r/2)$，取上确界不改变此值。

证明下界时固定任一允许的分解序列。先对等式各项施行命题 31.7 的基置换，再在每份的 $C$ 因子上投影到末 $m-r$ 位全零的坐标子空间。此操作保持分母与整除条件，且不增大范数误差。目标的所有非零坐标均得到保留，因此分母中的目标范数也不变。记变换后的一份目标为 $Y$，变换后的近似张量为 $Z'_k$。谱点在局部线性映射下的单调性给出

$$
\mathcal P(Z'_k)\le\mathcal P(Z_k).
$$

现在 $Y$ 是共享指标对应的对角张量之积。其三个因子维数分别为 $2^n,2^n,2^r$，故坐标总数为 $2^{2n+r}$，其中只有 $2^n$ 个非零坐标。算术估计中使用的是坐标总数。记

$$
\begin{aligned}
\eta_k&=\|L_k\|_F/\|B(f)\|_F^k,\\
\delta_k&=\log_2(1+3\eta_k)+\frac{b_k}{b_k+q_k}.
\end{aligned}
$$

投影后的相对误差仍以 $\eta_k$ 为上界。由假设 $\delta_k\to0$，充分大时 $\delta_k<1$。把三点直径 $1$、半周长 $3/2$ 以及 $Y^{\otimes k}$ 的坐标总数代入 [A01 定理 1.1 的式 (1.1)](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3)，移项后除以 $k$ 得

$$
\begin{aligned}
\frac{\mathcal P(Z_k)}k
&\ge \frac{\mathcal P(Z'_k)}k\\
&\ge n+\frac r2
 -\frac{\delta_k(2n+r)+
    \tfrac{3}{2k}\log_2 3}{1-\delta_k}.
\end{aligned}
$$

固定 $f$ 后，$n,r$ 均为常数，末项趋于零。故任一分解序列的下极限都至少为 $n+r/2$。再取下确界即得结论。$\square$

本推论也可从 A01 推论 1.2 得到。保留有限 $k$ 的不等式可以看清范围。若同时让输入维数随 $k$ 增大，尚须控制 $\delta_k(2n+r)$，相对范数误差趋于零本身不足以保证该项趋零。

## 最优值与单个近似张量的区别

设 $n=2$，$f$ 取 $I-J$ 或零映射。对 $f=I-J$ 有 $r=1$。若 $k\ge16$ 且 $\delta_k\le1/100$，则上式中的扣除项至多为

$$
\frac{5/100+(3/32)\log_2 3}{99/100}
<\frac14 .
$$

因此每个满足该条件的分解都满足 $\mathcal P(Z_k)/k>9/4$。零映射的精确分解只有 $2$。于是，给定这两个可能的映射，存在满足上述误差条件且单位谱值不超过 $9/4$ 的分解，恰当映射为零。

反过来，单个近似张量的高谱值不能推出 $f\ne0$。令 $T=B(0)$，两端的二元维数均为二，取

$$
Z=\sum_{a,b}e_{ab}\otimes e_{ab}
  \otimes(e_{00}+2e_{a0}).
$$

则 $T-Z$ 逐项为偶数。$C$ 处出现的向量为 $3e_{00}$ 与 $e_{00}+2e_{10}$，二者在复数域上线性独立，故可通过可逆换基化为两个基向量。于是 $a$ 由三点共享，$b$ 由两点共享，$\mathcal P(Z)=5/2$。对每个 $k$ 仍有 $T^{\otimes k}\equiv Z^{\otimes k}\pmod2$。取 $q_k=1,b_k=0,L_k=0$ 就得到单位谱值始终为 $5/2$ 的允许序列，而 $\mathscr C(T)=2$。故确定秩时必须保留定义 31.8 中的最优化。

## 由渐近谱代价恢复置换符号

**定理 31.10** 设 $\sigma$ 是 $n$ 个元素上的置换。在推论 31.9 的条件下，定义

$$
f_\sigma=I-P_\sigma,\qquad
E(\sigma)=(-1)^{2\mathscr C(B(f_\sigma))}.
$$

其中 $f_\sigma$ 视为 $\mathbb F_2^n$ 的自映射。则指数是整数，并且 $E(\sigma)=\operatorname{sgn}(\sigma)$。

**证明。** 将 $\sigma$ 分解为不交循环，把固定点计为长度为一的循环，记循环数为 $c(\sigma)$。向量 $x$ 属于 $\ker f_\sigma$ 当且仅当 $x=P_\sigma x$，即在每个循环上坐标恒定。各循环可独立取值，所以核的维数为 $c(\sigma)$。依次使用秩与零化度公式及推论 31.9 得

$$
\begin{aligned}
\operatorname{rank}_{\mathbb F_2}f_\sigma&=n-c(\sigma),\\
2\mathscr C(B(f_\sigma))&=3n-c(\sigma),\\
E(\sigma)&=(-1)^{n-c(\sigma)}.
\end{aligned}
$$

右乘对换 $(i\,j)$ 只交换 $\sigma(i),\sigma(j)$ 两个像。当 $i,j$ 属于不同循环时，交换后两个循环接成一个。当二者属于同一循环时，沿循环从 $i$ 到 $j$ 以及从 $j$ 到 $i$ 的两段各自闭合，成为两个循环。因而 $c(\sigma)$ 总改变一，$E$ 总反号。恒等置换的 $E$ 值为一，所以引理 31.1 中对换分解的论证给出 $E=\operatorname{sgn}$，特别地

$$
E(\sigma\tau)=E(\sigma)E(\tau).
$$

$\square$

由此，定理 31.5 可完全用这些极值的奇偶性表述。对乘法置换，交换两对元素不改变 $E$，每对内部的对换使 $E$ 反号。故由高斯引理有 $E(M_{a,p})=\chi_p(a)$。平移的 $E$ 值为一，因而 $E(A_R)=\chi_p(q)$，$E(A_C)=\chi_q(p)$。另一方面，按逆序对数计算得

$$
E(L_C^{-1}L_R)=(-1)^{\binom p2\binom q2}.
$$

利用 $L_C^{-1}L_R=A_C^{-1}A_R$ 便得到二次互反律。

这里的乘法律由置换复合对循环数的影响证明。独立张量积对应另一种运算。例如对同一对坐标连续交换两次得到恒等置换，相应的 $\mathscr C$ 为 $2$。若对两组独立坐标分别交换一次，则总维数为 $4$，总秩为 $2$，相应的 $\mathscr C$ 为 $5$。区分这两种运算也就区分了两项结论的来源。经典互反律可直接由循环与逆序计算证明。允许两种误差后极值仍给出该符号，这一结论依赖 A01，并且以 $I-P_\sigma$ 中预先指定的同一识别为前提。

## 习题

**习题 31.1** 设 $s,t$ 为任意正整数。证明行优先与列优先之间的置换为奇置换，当且仅当 $s,t$ 模 $4$ 的剩余都属于 $\{2,3\}$。再直接由循环分解验证 $s=t$ 的情形。

**习题 31.2** 设 $\sigma$ 的循环长度为 $\ell_1,\ldots,\ell_c$。对正整数 $j$，求 $\mathscr C(B(I-P_\sigma^j))$，并据此证明全部这些数值决定 $\sigma$ 的循环类型。假定 $n$ 已知，且推论 31.9 适用。

## 习题解答

**解答 31.1** 命题 31.4 的逆序对计数对任意矩形成立，符号为 $(-1)^{\binom s2\binom t2}$。因 $s(s-1)/2$ 为奇数恰当 $s\equiv2,3\pmod4$，结论成立。若 $s=t$，置换即 $(i,j)\mapsto(j,i)$，它固定对角线上的位置，在其余位置上有 $\binom s2$ 个对换。因为整数与其平方同奇偶，两种计算一致。

**解答 31.2** 长度为 $\ell$ 的循环可写作 $\mathbb Z/\ell\mathbb Z$ 上加一的平移。其 $j$ 次幂按加 $j$ 的轨道分成 $\gcd(\ell,j)$ 个循环。故

$$
2\mathscr C(B(I-P_\sigma^j))
=3n-\sum_{i=1}^c\gcd(\ell_i,j).
$$

令 $a_d$ 为长度被 $d$ 整除的循环数，$\varphi$ 为欧拉函数。按元素的阶分类计数循环群得 $\sum_{d\mid m}\varphi(d)=m$。从而

$$
\sum_i\gcd(\ell_i,j)=\sum_{d\mid j}\varphi(d)a_d.
$$

按 $j=1,\ldots,n$ 递增求解，因 $\varphi(j)>0$ 可逐次确定 $a_j$。再按 $j=n,\ldots,1$ 递减，从 $a_j$ 中扣去长度为 $2j,3j,\ldots$ 的循环数，即得长度恰为 $j$ 的循环数。
