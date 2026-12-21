# 第 40 章　Weil 配对、分圆特征与全级结构的连通分支

第 39 章将复椭圆曲线的全级结构写成挠点模上的有序基。正向格基的变换行列式为一，因而全级结构的复解析参数空间按模 $N$ 的单位分成 $\varphi(N)$ 个连通分支。要确定伽罗瓦群如何作用在这些分支上，需要一个由曲线及其标记代数地确定、同时能在复环面上显式计算的量。Weil 配对正好具有这两种描述。

本章固定整数 $N\ge2$，记 $R_N=\mathbb Z/N\mathbb Z$，$\mu_N$ 为 $N$ 次单位根群。对复环面取正向格基 $(1,\tau)$，其中 $\operatorname{Im}\tau>0$。挠点基按行书写，换基矩阵从右侧相乘。下面的解析公式和除子公式均采用这一顺序。

## 40.1　复环面上的行列式配对

设 $\Lambda_\tau=\mathbb Z+\mathbb Z\tau$，$E_\tau=\mathbb C/\Lambda_\tau$。取标准有序基

$$
P_0=\frac{1}{N}\bmod\Lambda_\tau,\qquad
Q_0=\frac{\tau}{N}\bmod\Lambda_\tau.
$$

对 $P,Q\in E_\tau[N]$，写

$$
P=\frac{a+b\tau}{N}\bmod\Lambda_\tau,\qquad
Q=\frac{c+d\tau}{N}\bmod\Lambda_\tau,
$$

其中 $a,b,c,d\in\mathbb Z$。两代表向量张成的平行四边形有向面积与基本平行四边形面积之比为

$$
\frac{ad-bc}{N^2}.
$$

这个比值依赖所选代表。例如 $N=5$ 时，代表 $1/5,\tau/5$ 给出比值 $1/25$，把第二向量加倍得到 $2/25$。若将第一代表换为 $1/5+1=6/5$ 而保留第二代表 $\tau/5$，两点在环面上不变，比值却成为 $6/25$。后一个变化量为 $1/5$。将面积比乘以 $5$ 再模去整数，便消除了这种代表依赖性。

**命题 40.1** 令 $\zeta_N=\exp(2\pi i/N)$。公式

$$
e_{\mathrm{an}}(P,Q)
=\exp\left(2\pi i\frac{ad-bc}{N}\right)
=\zeta_N^{ad-bc}
$$

在 $E_\tau[N]\times E_\tau[N]$ 上给出取值于 $\mu_N$ 的非退化交替双线性配对。$P,Q$ 组成 $R_N$ 基当且仅当配对值为本原 $N$ 次单位根。

**证明。** 更换任一代表只使相应的整数坐标加上 $N$ 的倍数，故行列式模 $N$ 不变。更换正向格基时，两个坐标列同时左乘一个行列式为一的整矩阵，行列式保持不变。由行列式对每列的线性性及交换两列时变号，得到

$$
\begin{aligned}
e_{\mathrm{an}}(P+P',Q)
 &=e_{\mathrm{an}}(P,Q)e_{\mathrm{an}}(P',Q),\\
e_{\mathrm{an}}(P,Q+Q')
 &=e_{\mathrm{an}}(P,Q)e_{\mathrm{an}}(P,Q'),\\
e_{\mathrm{an}}(P,P)&=1,\qquad
e_{\mathrm{an}}(Q,P)=e_{\mathrm{an}}(P,Q)^{-1}.
\end{aligned}
$$

这里 $\mu_N$ 的群运算写为乘法，$R_N$ 的标量作用写为乘方。若 $P$ 对所有 $Q$ 的配对均为一，分别代入 $P_0,Q_0$ 得

$$
1=\zeta_N^{-b}=\zeta_N^a.
$$

于是 $N\mid a,b$，即 $P=O$。另一变量同理。最后，两个坐标列构成可逆矩阵当且仅当 $ad-bc$ 是 $R_N$ 的单位，这与 $\zeta_N^{ad-bc}$ 的阶为 $N$ 等价。此论证也适用于合数 $N$。$\square$

在这一定义中，$\tau$ 和复指数参与了计算。即使结果属于代数数域，也不能直接对解析表达式施加任意域自同构，后者未必保持无穷级数或复拓扑。以下先用代数曲线上的有理函数构造配对，再证明它与命题 40.1 中的配对相等。

## 40.2　椭圆曲线的主除子

设 $E$ 为特征零代数闭域 $K$ 上的椭圆曲线，原点为 $O$。可先取 $K=\overline{\mathbb Q}$ 或 $\mathbb C$。对非零有理函数 $g\in K(E)^\times$，记

$$
\operatorname{div}(g)=\sum_{X\in E(K)}\operatorname{ord}_X(g)[X].
$$

其中 $\operatorname{ord}_X(g)$ 为局部参数展开的最低次数，零点处为正，极点处为负，只有有限项非零。除子群是以曲线上的点为基的自由阿贝尔群。特别地，$[A]+[B]$ 与 $[A+B]$ 分属不同次数，后一式中的加法在曲线群中进行。函数的乘积对应于主除子相加，商对应于主除子相减。

**引理 40.2** 设 $A_1,\ldots,A_m$ 和 $B_1,\ldots,B_m$ 为 $E(K)$ 的两列点，允许重复，且

$$
\sum_{i=1}^m A_i=\sum_{i=1}^m B_i
\quad\text{于 }E(K).
$$

则除子 $\sum_i[A_i]-\sum_i[B_i]$ 为主除子。

**证明。** 在平面 Weierstrass 模型上，过 $A,B$ 的直线与三次曲线的第三个交点为 $-(A+B)$，交点按重数计。通过 $A+B$ 的竖直线与曲线相交于 $A+B,-(A+B),O$。将两个射影线性形式的商限制到曲线，公共交点抵消，得到函数 $\ell_{A,B}$，满足

$$
\operatorname{div}(\ell_{A,B})
=[A]+[B]-[A+B]-[O].
$$

若 $A=B$，第一条直线取切线。若 $B=-A$ 且 $A\ne O$，直接用 $x-x(A)$，它在 $O$ 有二重极点，在 $A,-A$ 各有一重零点，二点相等时合为二重零点。若有一点为 $O$，取常数一。

令 $S_j=A_1+\cdots+A_j$，则

$$
\operatorname{div}\left(\prod_{j=2}^m\ell_{S_{j-1},A_j}\right)
=\sum_{j=1}^m[A_j]-[S_m]-(m-1)[O].
$$

在 $B$ 列上作同样的构造。因两列的群和相等，两个乘积相除即得所求。所有点若有代数坐标，所用直线与切线也均有代数系数。$\square$

这是椭圆曲线上度零除子判别的充分性部分。完整判别及其与群律的关系见 [Sutherland 第 23 讲定理 23.18 与推论 23.19](https://math.mit.edu/classes/18.783/2025/LectureNotes23.pdf#page=7)。

对 $P\in E[N]$，考虑乘法映射 $[N]:E\to E$ 与除子

$$
D_P=[N]^*([P]-[O])
=\sum_{NX=P}[X]-\sum_{NX=O}[X].
$$

在特征零下，$[N]$ 是次数 $N^2$ 的可分同源，两个纤维各有 $N^2$ 个点。复数情形也可直接由 $\tfrac1N\Lambda_\tau/\Lambda_\tau$ 计数。取 $R$ 满足 $NR=P$，第一纤维就是 $R+E[N]$。两列点的群和之差为

$$
\sum_{X\in E[N]}(R+X)-\sum_{X\in E[N]}X
=N^2R=NP=O.
$$

由引理 40.2，存在 $g_P\in K(E)^\times$ 满足 $\operatorname{div}(g_P)=D_P$。当 $E,P$ 定义在 $\overline{\mathbb Q}$ 上时，乘法映射的纤维有限且由代数方程给出，故所有除点均为代数点，可取 $g_P\in\overline{\mathbb Q}(E)^\times$。

例如在 $E_\tau$ 上取 $N=5,P=1/5\bmod\Lambda_\tau$。第二纤维 $E_\tau[5]$ 由原点与 $24$ 个五阶点组成，第一纤维由它平移 $1/25$ 得到。两列的代表和相差 $25\cdot(1/25)=1\in\Lambda_\tau$，故其环面群和相等。

## 40.3　平移商与伽罗瓦等变性

**定义 40.3（Weil 配对的平移公式）** 对 $P,Q\in E[N]$，定义

$$
e_{N,E}(P,Q)=\frac{g_P(X+Q)}{g_P(X)}.
$$

右端作为 $X$ 的有理函数是一个非零常数。以下在曲线明确时略去下标 $E$。另一常见约定将两个变量交换，见 [MIT 讲义注 23.21](https://math.mit.edu/classes/18.783/2025/LectureNotes23.pdf#page=10)。本章固定采用上式，稍后将证明交换两变量等价于取逆。

**命题 40.4** 上式与 $X$ 及 $g_P$ 的选择无关，取值于 $\mu_N$，关于第二变量为群同态。若 $\sigma$ 为底域的自同构，则

$$
e_{N,E^\sigma}(\sigma P,\sigma Q)
=\sigma\bigl(e_{N,E}(P,Q)\bigr).
$$

保持原点的曲线同构也保持配对值。

**证明。** 设 $t_Q(X)=X+Q$。因 $NQ=O$，有 $[N]\circ t_Q=[N]$。故 $t_Q^*D_P=D_P$，于是 $g_P\circ t_Q$ 与 $g_P$ 的商的除子为零。光滑射影连通曲线上没有极点的有理函数为常数，故该比值属于 $K^\times$。换用相同除子的另一函数，相差的非零常数在比值中消去。若要在一点实际计算，只需避开分子、分母的零极点。$P=O$ 时可取 $g_O=1$，$Q=O$ 时商显然也为一。

对 $Q,Q'\in E[N]$，插入中间因子得

$$
\begin{aligned}
\frac{g_P(X+Q+Q')}{g_P(X)}
&=\frac{g_P(X+Q+Q')}{g_P(X+Q)}
  \frac{g_P(X+Q)}{g_P(X)}\\
&=e_N(P,Q')e_N(P,Q).
\end{aligned}
$$

由 $NQ=O$ 得 $e_N(P,Q)^N=1$。等价地，沿 $Q$ 连续平移 $N$ 次，所有中间函数值相消。

将 $\sigma$ 同时作用于方程系数、点坐标与函数系数，曲线群律及乘法映射随之共轭。两纤维分别变为 $E^\sigma$ 上 $\sigma P$ 与 $O$ 的原像，局部重数保持，故 $\operatorname{div}(\sigma g_P)=D_{\sigma P}$。取平移商即得等变性。若 $\phi:E\to E'$ 为保持原点的同构，则 $g_P\circ\phi^{-1}$ 的除子为 $D_{\phi P}$，用 $\phi(X+Q)=\phi(X)+\phi(Q)$ 即得同构不变性。$\square$

这里的等变性只依赖代数运算。仍须证明这个平移商在复环面上具有预期的行列式公式，特别是确定指数的正负号。

## 40.4　Theta 乘积与解析公式的比较

令 $q=e^{2\pi i\tau}$，$w=e^{2\pi iz}$，于是 $|q|<1$。考虑整函数的无穷乘积

$$
\Theta(z)=(1-w)\prod_{m=1}^{\infty}
(1-q^mw)(1-q^m/w).
$$

在任一紧集上，$|w|,|1/w|$ 都有上界，故各因子与一之差的绝对值之和由收敛几何级数一致控制。去掉有限个初始因子，余下因子均在一的固定小邻域内，其对数级数一致绝对收敛。故乘积局部一致收敛，且除显式零因子外没有其他零点。每个 $w=q^j$，$j\in\mathbb Z$，恰使一个因子出现简单零点。因 $dw/dz=2\pi iw\ne0$，其在 $z$ 平面上的零点正是 $\Lambda_\tau$，均为一阶。

这一乘积与奇 theta 函数的标准乘积展开只差初等因子，可比较 [NIST 数学函数手册式 20.5.1](https://dlmf.nist.gov/20.5#E1)。该式使用的参数为这里 $q$ 的平方根。计算平移商只需要本式的两个变换律。平移 $1$ 时 $w$ 不变。平移 $\tau$ 时 $w$ 换成 $qw$，重排乘积后有

$$
\frac{\Theta(z+\tau)}{\Theta(z)}
=\frac{1-1/w}{1-w}=-w^{-1}.
$$

因此作为整函数恒等式，

$$
\Theta(z+1)=\Theta(z),\qquad
\Theta(z+\tau)=-e^{-2\pi iz}\Theta(z).
$$

**定理 40.5（解析与代数配对的一致性）** 在复一致化 $E(\mathbb C)\simeq\mathbb C/\Lambda_\tau$ 下，若 $P,Q$ 的代表分别为

$$
p_0=\frac{a+b\tau}{N},\qquad q_0=\frac{c+d\tau}{N},
$$

则定义 40.3 中的 Weil 配对满足

$$
e_N(P,Q)=\exp\left(2\pi i\frac{ad-bc}{N}\right).
$$

**证明。** 令

$$
R(z)=\frac{\Theta(z-p_0)}{\Theta(z)}.
$$

由变换律，$R(z+1)=R(z)$，$R(z+\tau)=e^{2\pi ip_0}R(z)$。于是 $R(Nz)$ 沿 $\tau$ 平移时的乘数为 $e^{2\pi iNp_0}=e^{2\pi ib\tau}$。令

$$
G_P(z)=e^{-2\pi ibz}R(Nz).
$$

因 $b\in\mathbb Z$，指数因子不改变横向周期，且恰好抵消沿 $\tau$ 的乘数。故 $G_P$ 为双周期亚纯函数，下降到 $E_\tau$。其分子零点为 $Nz\equiv p_0\pmod{\Lambda_\tau}$，分母零点为 $Nz\equiv0\pmod{\Lambda_\tau}$，重合时相消。因此 $G_P$ 的除子恰为 $D_P$。它与代数函数 $g_P$ 的解析拉回之商在紧环面上没有零极点，故为非零常数。

平移 $q_0$，再用 $Nq_0=c+d\tau$，得到

$$
\begin{aligned}
e_N(P,Q)
&=\frac{G_P(z+q_0)}{G_P(z)}\\
&=e^{-2\pi ibq_0}
  \frac{R(Nz+c+d\tau)}{R(Nz)}\\
&=e^{-2\pi ibq_0}e^{2\pi idp_0}\\
&=\exp\left(2\pi i\frac{ad-bc}{N}\right).
\end{aligned}
$$

最后一步中含 $\tau$ 的两项 $bd\tau/N$ 恰好抵消。$\square$

由命题 40.1，Weil 配对关于第一变量也为群同态，且是交替、非退化的。特别地，

$$
e_N(P_0,Q_0)=\zeta_N,\qquad e_N(Q_0,P_0)=\zeta_N^{-1}.
$$

对定义在代数数域上的椭圆曲线，固定复嵌入即可使用上述比较。一般特征零情形也可将涉及的有限多个方程、点、除点与函数系数置于一个有限生成的特征零子域，再取该子域的复嵌入验证代数恒等式。上述解析证明没有直接涉及正特征。

## 40.5　外平方与分圆特征

**命题 40.6（换基公式）** 设 $(P,Q)$ 是 $E[N]$ 的一组 $R_N$ 基，$\zeta=e_N(P,Q)$。若

$$
(P',Q')=(P,Q)
\begin{pmatrix}a&c\\ b&d\end{pmatrix},
$$

则 $P'=aP+bQ$，$Q'=cP+dQ$，并且

$$
e_N(P',Q')=\zeta^{ad-bc}.
$$

**证明。** 使用双线性展开，

$$
\begin{aligned}
e_N(aP+bQ,cP+dQ)
&=e_N(P,P)^{ac}e_N(P,Q)^{ad}\\
&\quad\cdot e_N(Q,P)^{bc}e_N(Q,Q)^{bd}\\
&=\zeta^{ad-bc}.
\end{aligned}
$$

$\square$

将 $\mu_N$ 视为一个 $R_N$ 模，模加法为乘法，标量作用为乘方。交替双线性配对诱导自然映射

$$
\bigwedge\nolimits^2_{R_N}E[N]\longrightarrow\mu_N,
\qquad P\wedge Q\longmapsto e_N(P,Q).
$$

左端由任一基的外积自由生成，右端由任一本原 $N$ 次单位根自由生成。由于基的配对值为本原根，该映射是同构。等变性说明此同构还保持伽罗瓦作用，因而不能仅从两个模同阶得到。

**推论 40.7（行列式特征）** 对 $E/\mathbb Q$，设 $G_{\mathbb Q}=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$，在有序基 $(P,Q)$ 下写

$$
(\sigma P,\sigma Q)=(P,Q)\rho_{E,N}(\sigma),
\quad \sigma\in G_{\mathbb Q}.
$$

则 $\rho_{E,N}:G_{\mathbb Q}\to\mathrm{GL}_2(R_N)$ 满足

$$
\det\rho_{E,N}=\chi_N^{\mathrm{cyc}},
$$

其中模 $N$ 分圆特征由 $\sigma\zeta=\zeta^{\chi_N^{\mathrm{cyc}}(\sigma)}$ 定义。

**证明。** $\sigma$ 保持曲线群律，故在 $E[N]$ 上为 $R_N$ 线性自同构。因 $\sigma$ 固定整数标量，对 $\sigma\tau$ 先作用 $\tau$ 再作用 $\sigma$ 得矩阵乘积 $\rho_{E,N}(\sigma)\rho_{E,N}(\tau)$。本原根经 $\sigma$ 仍为本原根，其指数是 $R_N$ 的单位，换用 $\zeta^u$，$u\in R_N^\times$，不会改变该指数。由换基公式与命题 40.4，

$$
\zeta^{\det\rho_{E,N}(\sigma)}
=e_N(\sigma P,\sigma Q)
=\sigma\zeta
=\zeta^{\chi_N^{\mathrm{cyc}}(\sigma)}.
$$

$\zeta$ 的阶为 $N$，故两指数在 $R_N^\times$ 中相同。$\square$

若只指定一个循环子群，其中任意两点都为同一个点的倍数，配对恒为一，无法据此恢复行列式。第 39 章中循环子群足以确定相应商同源，此处则需要完整的有序基。

## 40.6　全级模曲线的分支与定义域

沿用定理 39.10 的记号，$Y^{\mathrm{all}}(N)$ 参数化带有 $E[N]$ 有序基的椭圆曲线。复数上的一个标记写成 $(P,Q)=(P_0,Q_0)M$。由命题 40.6，

$$
e_N(P,Q)=\zeta_N^{\det M}.
$$

正向格基变换在挠点上的行列式为一。反过来，两个标记矩阵若行列式相同，则它们相差一个 $\mathrm{SL}_2(R_N)$ 变换。利用引理 39.9 的约化满射 $\mathrm{SL}_2(\mathbb Z)\to\mathrm{SL}_2(R_N)$，这正给出相同连通分支。因此本原单位根逐一标记 $\varphi(N)$ 个复解析连通分支。

**定理 40.8（模曲线的代数模型，经典输入）** 在特征零下，全级有序基的模问题有定义在 $\mathbb Q$ 上的粗模曲线。其几何点由带标记曲线的同构类给出，伽罗瓦作用为曲线及标记的共轭。Weil 配对给出从该曲线到本原 $N$ 次单位根的有限概形的态射，指定本原根 $\zeta$ 的分支有定义在 $\mathbb Q(\zeta)$ 上的模型。

可参阅 [Milne 模函数讲义第 8 节](https://www.jmilne.org/math/CourseNotes/MF.pdf#page=100) 和 [Rouse、Sutherland、Zureick-Brown 关于模曲线几何分支的叙述](https://jvoight.github.io/articles/RSZB-ellAdicImages-arxiv-7.pdf#page=9)。低级别可能有保持标记的非平凡自同构，因此此处采用粗模曲线的几何点表述。单条曲线上的配对等变性已由命题 40.4 证明。要将这些点上定义的量组成模曲线的代数态射，还需要模问题的代数构造以及族上的相容性。

**推论 40.9** 在上述有理模型内，标号为 $\zeta$ 的指定几何分支的最小定义数域为 $\mathbb Q(\zeta)$。

**证明。** 若记该分支为 $Y_\zeta$，则由等变性 $\sigma(Y_\zeta)=Y_{\sigma\zeta}$。不同本原根对应不同分支，故保持 $Y_\zeta$ 的伽罗瓦子群恰为固定 $\zeta$ 的子群。若 $Y_\zeta$ 作为指定子曲线定义在数域 $K$ 上，则 $G_K$ 保持它，从而 $\zeta\in K$。另一方面，定理 40.8 给出 $\mathbb Q(\zeta)$ 上的模型。$\square$

在这里保留了分支在全级模问题中的嵌入。若只考虑抽象曲线，可能有更小的定义域。例如抽象射影直线有有理模型，而在若干共轭分支中指定其中一条还涉及其标记。复共轭将 $\zeta_N^u$ 送到 $\zeta_N^{-u}$，故将 $u$ 分支送到 $-u$ 分支。解析上，复共轭反转格基定向，恢复正向基时须再改变一根基向量的方向，行列式相应变号。

## 40.7　算术 Frobenius 在分支上的作用

设 $\ell\nmid N$ 为素数。取含有 $\mu_N$ 的有限伽罗瓦扩张 $K/\mathbb Q$，选定 $\mathfrak l\mid\ell$。分解群由保持 $\mathfrak l$ 的自同构组成，惯性群是其作用于剩余域的核。由素理想分解定理，分解群到剩余域伽罗瓦群的映射为满射。称诱导剩余域映射 $x\mapsto x^\ell$ 的任一提升为算术 Frobenius 提升。参阅 [MIT 代数数论第 7 讲](https://math.mit.edu/classes/18.785/2021fa/LectureNotes7.pdf#page=6)。

**命题 40.10** 若 $\ell\nmid N$，则 $\mathbb Q(\mu_N)/\mathbb Q$ 在 $\ell$ 处未分歧。算术 Frobenius 在全级分支上作用为 $u\mapsto\ell u$。对任意 $E/\mathbb Q$ 及相应的算术 Frobenius 提升，

$$
\det\rho_{E,N}(\widetilde{\operatorname{Frob}}_\ell)
=\ell\bmod N.
$$

**证明。** 所有单位根均为代数整数。将恒等式

$$
X^N-1=\prod_{\xi\in\mu_N}(X-\xi)
$$

在 $\mathfrak l$ 处约化。因 $\ell\nmid N$，导数 $NX^{N-1}$ 在每个根处非零，故约化后的根两两不同。惯性群将每个单位根送到与之同余的单位根，只能逐个固定。因此其在分圆域上的限制平凡。对算术 Frobenius 提升 $\sigma$，$\sigma\xi$ 与 $\xi^\ell$ 在 $\mathfrak l$ 处同余，又同属 $\mu_N$，故 $\sigma\xi=\xi^\ell$。由分支标号与推论 40.7 即得结论。$\square$

这里可先扩大 $K$ 使其包含 $E[N]$ 的坐标。即使整个挠点扩张在 $\ell$ 处分歧，不同 Frobenius 提升在 $\mu_N$ 上的作用仍然相同，因而其行列式仍确定。若采用几何 Frobenius，右端应换为 $\ell^{-1}\bmod N$。

**例 40.11** 取 $N=5,\ell=2$，四个分支的算术 Frobenius 置换为

$$
1\longmapsto2\longmapsto4\longmapsto3\longmapsto1.
$$

在分支层面，这与把第二个基向量加倍产生的作用相同。单凭分支作用不能断定某条曲线上的实际挠点变换就是 $(P,Q)\mapsto(P,2Q)$。例如模 $5$ 的两个矩阵

$$
\begin{pmatrix}1&0\\0&2\end{pmatrix},
\qquad
\begin{pmatrix}0&-2\\1&0\end{pmatrix}
$$

行列式同为 $2$，第一个固定第一基向量，第二个的固定向量却必须满足 $x=-2y,y=x$，故仅有零向量。

## 40.8　分支上的二次特征与高斯和

取不同奇素数 $p,\ell$，令 $\pi_{\ell,p}$ 表示 $\ell$ 在 $p$ 级分支上的算术 Frobenius 置换。依命题 40.10，它是 $\mathbb F_p^\times$ 上的乘法 $u\mapsto\ell u$。补入固定点零不会改变置换符号，故由引理 31.3，

$$
\operatorname{sgn}(\pi_{\ell,p})=\chi_p(\ell),
$$

其中 $\chi_p$ 表示勒让德符号。取 $p=7,\ell=11$ 时，$11\equiv4\pmod7$，六个分支形成两个三循环

$$
(1\ 4\ 2),\qquad (3\ 5\ 6).
$$

反过来，$7$ 在模 $11$ 的单位群中有阶 $10$，十个分支形成一个循环。两个置换的符号分别为正和负。

利用分支的配对值，还可直接复现第 30 章的高斯和计算。固定本原 $p$ 次单位根 $\zeta$，定义

$$
g=\sum_{a=1}^{p-1}\chi_p(a)\zeta^a.
$$

换初始根为 $\zeta^u$ 时，变量替换 $a\mapsto au$ 表明新和为 $\chi_p(u)g$。特别地，$\ell$ 处算术 Frobenius 将 $g$ 送到 $\chi_p(\ell)g$。为求 $g^2$，约定 $\chi_p(0)=0$，在双重和中置 $x=ty$，$y\ne0$，则

$$
\begin{aligned}
g^2
&=\sum_{t\in\mathbb F_p}\chi_p(t)
 \sum_{y\in\mathbb F_p^\times}\zeta^{(t+1)y}\\
&=(p-1)\chi_p(-1)-\sum_{t\ne-1}\chi_p(t)\\
&=p\chi_p(-1)=:p^\ast.
\end{aligned}
$$

内和在 $t=-1$ 时为 $p-1$，其余情形为 $-1$，最后用了 $\sum_t\chi_p(t)=0$。因 $\ell\ne p$，$g^2=p^\ast$ 在 $\ell$ 处非零，故可在剩余域中除以 $g$。比较 Frobenius 的两种表示并用 Euler 判别法，

$$
\begin{aligned}
\chi_p(\ell)&\equiv g^{\ell-1}
=(p^\ast)^{(\ell-1)/2}\\
&\equiv\chi_\ell(p^\ast)\pmod{\mathfrak l}.
\end{aligned}
$$

两边均为 $\pm1$ 且 $\ell$ 为奇素数，故在整数中相等。由 $\chi_p(-1)=(-1)^{(p-1)/2}$ 得

$$
\chi_p(\ell)\chi_\ell(p)
=(-1)^{(p-1)(\ell-1)/4}.
$$

该论证的算术部分是高斯和的平方恒等式和单位根的约化。模曲线说明这些单位根如何由挠点基产生，并将乘法置换解释为几何分支上的伽罗瓦作用。

## 40.9　分支置换的渐近谱值

给定 $m$ 个元素上的置换 $\pi$，定义二元置换矩阵 $P_\pi e_j=e_{\pi(j)}$，并令

$$
f_\pi=I-P_\pi:\mathbb F_2^m\longrightarrow\mathbb F_2^m.
$$

沿用第 31 章的三点张量及定义 31.8 的渐近极值，以下用 $c(\pi)$ 表示这一极值，循环数另记为 $s$。

$$
\begin{aligned}
B(f_\pi)&=\sum_{x\in\mathbb F_2^m}
e_x\otimes e_x\otimes e_{f_\pi(x)},\\
c(\pi)&=\mathscr C(B(f_\pi)).
\end{aligned}
$$

计算 $s$ 时，不动点各计为一个循环。$f_\pi(x)=0$ 当且仅当 $x$ 在每一个循环上取常值，故核维数为 $s$，秩为 $m-s$。依 [A01 定理 1.1](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3) 及推论 31.9，

$$
c(\pi)=m+\frac{m-s}{2},\qquad
(-1)^{2c(\pi)}=\operatorname{sgn}(\pi).
$$

例如 $\pi_{11,7}$ 的值为 $6+(6-2)/2=8$，$\pi_{7,11}$ 的值为 $10+(10-1)/2=29/2$。补入不动点零时，$m,s$ 同时增加一，极值增加一，符号保持不变。于是有

$$
\begin{aligned}
(-1)^{2c(\pi_{\ell,p})}
&=\chi_p(\ell),\\
(-1)^{2c(\pi_{\ell,p})+
2c(\pi_{p,\ell})}
&=(-1)^{(p-1)(\ell-1)/4}.
\end{aligned}
$$

第一个等式把置换符号写成允许两类误差的渐近极值，使用了 A01 的估计。第二个等式还用到两个素数交换时二次特征间的关系，这一关系已由高斯和证明。

最后考察极值 $c$ 能确定多少分支信息。记 $T_u$ 为 $R_N^\times$ 上的乘法置换，$m=\varphi(N)$。若 $u$ 的阶为 $d$，则对每个单位 $v$，

$$
T_u^j(v)=v\quad\Longleftrightarrow\quad u^j=1.
$$

所有循环均长 $d$，故 $s=m/d$，单个 $c(T_u)$ 在 $m$ 已知时恰好确定 $d$。例如模 $5$ 的乘二与乘三互为逆置换，各有一个四循环，极值均为 $11/2$。即使保留精确极值，仍无法由它单独区分这两种作用。

若已固定全体分支的共同标号及各 $T_u$ 的作用，则可比较相对置换 $T_u^{-1}\pi$。其极值 $c(T_u^{-1}\pi)$ 等于 $m$ 当且仅当它有 $m$ 个循环，即 $\pi=T_u$。其余情形下至多有 $m-1$ 个循环，极值至少为 $m+1/2$。以模 $5$ 的 $T_2$ 为参照，$\pi=T_2$ 时相对置换的极值为 $4$，$\pi=T_3$ 时相对置换为 $T_4$，由两个二循环组成，极值为 $5$。这一比较使用了额外给定的参照作用。下一章考察忘掉全级标记后位于同一连通分支的复乘点，此时还须利用曲线的自同态与相应的理想类作用。

## 40.10　习题

**习题 40.1** 取 $N=6$，令 $P=2P_0+3Q_0$。求 $P$ 的阶、$e_6(P,P_0)$ 和 $e_6(P,Q_0)$ 的阶，构造 $Q$ 使 $e_6(P,Q)=\zeta_6$。说明在合数级别仅分别检验与两个标准基向量的配对时须注意什么。

**习题 40.2** 取 $N=7,\ell=11$。写出几何 Frobenius 在全部分支上的循环分解。比较它和算术 Frobenius 的行列式特征、置换符号及渐近谱值。若以算术 Frobenius 的作用为参照，求两者的相对谱值。

## 40.11　习题解答

**解答 40.1** $kP=O$ 要求 $6\mid2k$ 且 $6\mid3k$，即 $3\mid k$ 且 $2\mid k$，故 $P$ 的阶为 $6$。两个配对分别为 $\zeta_6^{-3}$ 与 $\zeta_6^2$，阶为 $2,3$。取 $Q=P_0+2Q_0$，有 $2\cdot2-3\cdot1=1$，故 $e_6(P,Q)=\zeta_6$。满阶点与两个标准基向量的配对可以都非本原，二者共同生成的子群才给出全部配对值。

**解答 40.2** 算术 Frobenius 的乘数为 $4$，几何 Frobenius 的乘数为 $4^{-1}=2\bmod7$，循环为 $(1\ 2\ 4),(3\ 6\ 5)$。两者的行列式特征分别为 $4,2$，置换符号均为正，渐近谱值均为 $8$。相对置换为 $T_4^{-1}T_2=T_4$，故相对谱值也为 $8$。与恒等相对置换的谱值 $6$ 相比，这个值区分了两种作用。
