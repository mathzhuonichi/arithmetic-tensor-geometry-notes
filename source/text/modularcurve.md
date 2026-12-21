# 复椭圆曲线的模空间、级结构与连通分支

## 复环面上的挠点标记

令 $\mathfrak H=\{\tau\in\mathbb C:\operatorname{Im}\tau>0\}$ 为上半平面。对 $\tau\in\mathfrak H$ 取格

$$
\Lambda_\tau=\mathbb Z+\mathbb Z\tau .
$$

相差格元素的复数确定同一点，于是得到一维复环面 $E_\tau=\mathbb C/\Lambda_\tau$。复数加法在商上诱导群运算，原点记为 $O$。作为实流形，它有两个实维数。取 $0\le x,y<1$，每个点恰有一个形如 $x+y\tau$ 的代表。

先取 $\tau=i$，考察 $P=1/5$ 与 $Q=i/5$ 在环面上的像。二者生成由 $25$ 个点组成的五挠子群。$(P,P+Q)$ 也是一组基，因为 $Q=(P+Q)-P$。$(P,2Q)$ 同样是基，因为 $3(2Q)=Q$。

<!-- FIG:torus -->

两种基变换在抽象有限群上均可逆，但当格随 $\tau$ 连续变化时，可由连续变形实现的基变换还要满足行列式条件。为说明这个条件，在每个 $\tau$ 上用 $(a,b)\in(\mathbb Z/5\mathbb Z)^2$ 标记点

$$
\frac{a+b\tau}{5}\pmod{\Lambda_\tau}.
$$

在坐标 $(x,y)\bmod\mathbb Z^2$ 下，五挠点恰对应一个与 $\tau$ 无关的有限离散子集。因此沿上半平面内的一条连续路径选取五挠点时，坐标 $(a,b)$ 必保持不变。路径终点的环面若与起点环面同构，利用某个同构把终点的标记送回起点，就得到原五挠子群上的一个变换。下面先确定所有这样的同构，再研究带标记对象的参数空间。

## 环面的全纯同态与格的基变换

**命题 39.1** 设 $\Lambda,\Lambda'\subset\mathbb C$ 为秩二格。任一全纯群同态 $E=\mathbb C/\Lambda\to E'=\mathbb C/\Lambda'$ 都由唯一的 $\alpha\in\mathbb C$ 诱导，其形式为

$$
z\bmod\Lambda\longmapsto\alpha z\bmod\Lambda'.
$$

其中 $\alpha\Lambda\subseteq\Lambda'$。此同态为同构当且仅当 $\alpha\ne0$ 且 $\alpha\Lambda=\Lambda'$。

**证明。** 在源与靶的原点附近各取一个商映射单射的小圆盘，将同态局部提升为满足 $F(0)=0$ 的全纯函数。对充分小的 $z,w$，差 $F(z+w)-F(z)-F(w)$ 落在离散集 $\Lambda'$ 中，且连续依赖于 $z,w$，在原点为零。因此缩小圆盘后该差恒为零。对 $w$ 在零处求导，得到 $F'(z)=F'(0)$，故 $F(z)=\alpha z$。

对任意 $z\in\mathbb C$，可取充分大的正整数 $m$ 使 $z/m$ 落入圆盘。由同态性，$z$ 的像是 $z/m$ 的像的 $m$ 倍，故局部公式在整个商上成立。导数确定 $\alpha$ 的唯一性。映射与代表无关恰当 $\alpha\Lambda\subseteq\Lambda'$。若 $\alpha\ne0$，诱导的映射为满射，核为 $\alpha^{-1}\Lambda'/\Lambda$，故同构条件如所述。$\square$

乘以非零复数保持实平面的定向。对格的一组正向基 $(\omega_1,\omega_2)$，将它同乘 $\omega_1^{-1}$ 后得到 $(1,\tau)$，其中 $\tau=\omega_2/\omega_1\in\mathfrak H$。同一格的两组基之间的变换矩阵及其逆均为整矩阵，故行列式为 $\pm1$，正向条件使之为一。

按照模函数的通常约定，将 $\Lambda_\tau$ 的另一组正向基写为

$$
\begin{aligned}
u&=d+c\tau,\qquad v=b+a\tau,\\
ad-bc&=1,\qquad
\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
\end{aligned}
$$

两根基向量在旧基下的列坐标组成矩阵

$$
A_\gamma=\begin{pmatrix}d&b\\c&a\end{pmatrix}.
$$

将第一根基向量重新归一化为一，第二根变为 $v/u$。于是

$$
\gamma\tau=\frac{a\tau+b}{c\tau+d},
\qquad
\operatorname{Im}(\gamma\tau)=
\frac{\operatorname{Im}\tau}{\lvert c\tau+d\rvert^2}.
$$

后一式由分子分母同乘分母的共轭得到，表明新参数仍在上半平面。这些分式线性变换按矩阵乘法复合，给出 $\mathrm{SL}_2(\mathbb Z)$ 在 $\mathfrak H$ 上的作用。

这里约定从 $E_{\gamma\tau}$ 映回 $E_\tau$，同构为乘以 $c\tau+d$。它把终点的标准基送到 $u,v$，所以在格的列坐标中使用 $A_\gamma$。若沿相反方向传递坐标，则须用 $A_\gamma^{-1}$。这个方向约定也将用于挠点基与 Weil 配对。

最常用的两个变换为

$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

$T$ 将 $\tau$ 送到 $\tau+1$，对应基 $(1,1+\tau)$。$S$ 将 $\tau$ 送到 $-1/\tau$，对应基 $(\tau,-1)$。沿直线从 $i$ 到 $i+1$，连续取标准五挠点 $1/5,\tau/5$，终点格与起点格相同，得到标记 $(P,P+Q)$。相反，$(P,2Q)$ 相对于 $(P,Q)$ 的行列式模 $5$ 等于二，而任何 $A_\gamma$ 的行列式均为一，因此不能用上述路径和同构实现这一变换。

## 上半平面的商与基本域

**推论 39.2** 带原点的复环面按全纯群同构分类，其同构类的集合为

$$
Y(1)(\mathbb C)=\mathrm{SL}_2(\mathbb Z)\backslash\mathfrak H
$$

**证明。** 每个格经复数伸缩可归一化为 $\Lambda_\tau$。若 $E_\tau$ 和 $E_{\tau'}$ 同构，由命题 39.1 可将一方的格伸缩到另一方。伸缩后的正向基与原基之间有行列式一的整基变换，故 $\tau'$ 与 $\tau$ 在同一轨道内。反之，上节已为每个 $\gamma$ 构造出所需同构。$\square$

这里要区别给定参数的环面 $E_\tau$ 与参数曲线 $Y(1)$。前者的点可以相加，后者的点则代表整个带原点环面的同构类。可参看 [Sutherland 的复环面讲义](https://math.mit.edu/classes/18.783/2025/LectureNotes16.pdf#page=1)和[模曲线讲义](https://math.mit.edu/classes/18.783/2025/LectureNotes18.pdf#page=1)。

**命题 39.3** 每个 $\mathrm{SL}_2(\mathbb Z)$ 轨道都与以下区域相交，且该区域的内部没有两个不同点属于同一轨道。

$$
-\frac12\le\operatorname{Re}\tau\le\frac12,\qquad
\lvert\tau\rvert\ge1 .
$$

**证明。** 格在每个有界圆盘内仅有有限多个点，故存在最短非零格向量 $\omega_1$。其在任一格基下的两个整数坐标互素，否则可同时除以公共因子得到更短的格向量。由贝祖等式，可将 $\omega_1$ 补为正向基。以 $\omega_1$ 为单位，在第二个向量上加减第一向量的整数倍，使所得 $\tau$ 的实部落入所给区间。最短性保证 $|\tau|\ge1$。

若两个不等式均严格，则 $\operatorname{Im}\tau>\sqrt3/2$。对 $m+n\tau\ne0$，若 $|n|\ge2$，其虚部绝对值已大于 $\sqrt3$。若 $|n|=1$，则 $|\operatorname{Re}\tau|<1/2$ 说明它的长度至少为 $|\tau|>1$。因此最短向量只有 $\pm1$。同一轨道中另一个内部代表也以最短向量为首向量，二者最多同时反向。确定第一向量后，第二向量只能相差第一向量的整数倍。实部的严格限制使这个整数为零。$\square$

两条竖直边由 $T$ 配对，单位圆弧的左右两半由 $S$ 配对。弧顶 $i$ 是 $S$ 的不动点，对应具有乘以 $i$ 的自同构的正方格。弧的两个端点代表同一个六角格。这里出现的额外自同构会影响带级结构的同构类数。

## Weierstrass 函数与椭圆曲线方程

格参数 $\tau$ 可以是超越数。为了讨论椭圆曲线的算术性质，需要将复环面的群结构同代数方程联系起来。对任意格 $\Lambda$ 定义 Weierstrass 函数

$$
\wp(z)=\frac{1}{z^2}+
 \sum_{\omega\in\Lambda\setminus\{0\}}
 \left(\frac{1}{(z-\omega)^2}-\frac{1}{\omega^2}\right).
$$

**命题 39.4** 上式在 $\mathbb C\setminus\Lambda$ 上局部一致绝对收敛，定义偶的亚纯双周期函数。写 $G_k=\sum_{\omega\in\Lambda\setminus\{0\}}\omega^{-k}$，$k>2$。则

$$
\begin{aligned}
y^2&=4x^3-g_2x-g_3,\\
x&=\wp(z),\qquad y=\wp'(z),\\
g_2&=60G_4,\qquad g_3=140G_6.
\end{aligned}
$$

**证明。** 在任一避开格点的紧集上，若 $|\omega|$ 充分大，则

$$
\frac{1}{(z-\omega)^2}-\frac1{\omega^2}
=\frac{2z\omega-z^2}{\omega^2(z-\omega)^2}
=O(|\omega|^{-3}).
$$

半径介于 $R$ 与 $2R$ 的圆环中格点个数为 $O(R^2)$，这是因为以这些格点为中心可放置半径固定、互不相交的小圆盘。故该圆环的贡献为 $O(R^{-1})$。取 $R$ 按二的幂增长就得到收敛几何级数。于是级数在所述紧集上一致绝对收敛，并可逐项求导。配对 $\omega,-\omega$ 可知 $\wp$ 为偶函数。

导函数为 $\wp'(z)=-2\sum_{\omega\in\Lambda}(z-\omega)^{-3}$，绝对收敛使它在平移格向量后不变。因此对每个 $\lambda\in\Lambda$，$\wp(z+\lambda)-\wp(z)$ 是常数。将 $z$ 换为 $-z-\lambda$，偶性使这个常数变号，故常数为零。这就证明了双周期性。

在原点附近展开，利用相反格点抵消奇次项，得到

$$
\begin{aligned}
\wp(z)&=z^{-2}+3G_4z^2+5G_6z^4+\cdots,\\
\wp'(z)&=-2z^{-3}+6G_4z+20G_6z^3+\cdots .
\end{aligned}
$$

相乘可得

$$
\begin{aligned}
\wp'(z)^2&=4z^{-6}-24G_4z^{-2}-80G_6+O(z^2),\\
4\wp(z)^3&=4z^{-6}+36G_4z^{-2}+60G_6+O(z^2).
\end{aligned}
$$

因此 $\wp'^2-4\wp^3+60G_4\wp+140G_6$ 在原点正则且取值为零。双周期性保证它在所有格点都正则，其余点本来就正则。此整函数在一个闭基本平行四边形上有界，从而在全平面有界，依 Liouville 定理恒为常数。代入原点可知此常数为零。$\square$

**定理 39.5（复椭圆曲线的解析一致化，引用）** 由格 $\Lambda$ 得到的仿射三次曲线 $y^2=4x^3-g_2x-g_3$ 的射影闭包光滑。令格的零类对应无穷远点 $O$，其余类对应 $(\wp(z),\wp'(z))$，则该映射给出复环面到椭圆曲线复点群的全纯同构，环面加法对应弦切加法。反过来，每条复椭圆曲线都由某个格得到。

命题 39.4 只证明了坐标函数满足三次方程。光滑性、同构性及逆向的一致化定理采用 [MIT 椭圆曲线第十五讲](https://math.mit.edu/classes/18.783/2025/LectureNotes15.pdf)和[第十六讲定理 16.4](https://math.mit.edu/classes/18.783/2025/LectureNotes16.pdf#page=4)中的经典结果。

## 模不变量与特殊自同构

**定义 39.6** 定义格 $\Lambda$ 的模不变量

$$
j(\Lambda)=1728\frac{g_2^3}{g_2^3-27g_3^2}.
$$

分母非零由光滑性保证。记 $j(\tau)=j(\Lambda_\tau)$。

**命题 39.7** 两个复椭圆曲线同构当且仅当其 $j$ 不变量相同。若 $j\ne0,1728$，保持原点的自同构只有 $\pm1$。

**证明。** 以 $\alpha\in\mathbb C^\times$ 将格伸缩为 $\alpha\Lambda$ 时，$g_2,g_3$ 分别乘以 $\alpha^{-4},\alpha^{-6}$，故 $j$ 的分子与分母都乘以 $\alpha^{-12}$。由命题 39.1 及定理 39.5，同构环面有相同的 $j$。

反过来，设两组系数为 $g_2,g_3$ 与 $g'_2,g'_3$。若各项非零，令 $u=g'_2/g_2$，$v=g'_3/g_3$。由 $j$ 相同可得 $u^3=v^2$。取 $\alpha^{-2}=v/u$，便有 $\alpha^{-4}=u,\alpha^{-6}=v$，所以伸缩第一格后，两曲线方程相同。若一组中的 $g_2=0$，则 $j=0$，另一组也有 $g'_2=0$，可按非零的 $g_3$ 比例取六次根。若 $g_3=0$，则 $j=1728$，类似地取四次根即可。

最后，若 $j\ne0,1728$，自同构 $\alpha\Lambda=\Lambda$ 必满足 $\alpha^4=\alpha^6=1$，即 $\alpha=\pm1$。$\square$

对于正方格，乘以 $i$ 保持格不变，而 $i^{-6}=-1$，故 $g_3=0$，得到 $j=1728$。六角格在乘以本原六次单位根后不变，迫使 $g_2=0$，故 $j=0$。在这两种情形，保持原点的自同构群分别为四次与六次单位根群。

## 级结构与同余子群

**定义 39.8** 对 $N\ge2$，称 $E[N]=\{P\in E:NP=O\}$ 为椭圆曲线的 $N$ 挠子群。由格表示直接得到

$$
E_\tau[N]=\frac{\tfrac1N\Lambda_\tau}{\Lambda_\tau}
 \simeq(\mathbb Z/N\mathbb Z)^2 .
$$

置 $R_N=\mathbb Z/N\mathbb Z$，记 $P_0=1/N$ 与 $Q_0=\tau/N$ 在环面上的像。它们构成 $E_\tau[N]$ 的一组有序 $R_N$ 基。

点 $aP_0+bQ_0$ 的阶为 $N/\gcd(a,b,N)$。事实上，其 $k$ 倍为零当且仅当 $N\mid ka,kb$。若 $g=\gcd(a,b,N)$，用贝祖等式知这两个条件等价于 $N\mid kg$。故恰为 $N$ 阶的点对应于满足 $\gcd(a,b,N)=1$ 的向量。$E[N]$ 中也包含阶为 $N$ 的真因子的点。

常用的三种级结构及其标准标记如下。全级结构暂先取包含标准基的连通分支。

| 参数空间 | 级结构 | 标准标记 |
|---|---|---|
| $Y_0(N)$ | 一个阶为 $N$ 的循环子群 | $\langle P_0\rangle$ |
| $Y_1(N)$ | 一个恰为 $N$ 阶的点 | $P_0$ |
| $Y(N)$ 的标准分支 | $E[N]$ 的一组有序基 | $(P_0,Q_0)$ |

同构要求保持指定的结构。指定循环子群时，生成元可以改变。指定一个点时，该生成元必须保持。指定有序基时，两个点都必须分别保持。

从 $E_{\gamma\tau}$ 映回 $E_\tau$ 时，终点的两个标准挠点依次变为 $dP_0+cQ_0$ 和 $bP_0+aQ_0$。所以在 $\mathrm{SL}_2(\mathbb Z)$ 中保持三种标准标记的同余子群分别由以下模 $N$ 条件定义。

$$
\begin{aligned}
\Gamma_0(N)&:\quad c=0,\\
\Gamma_1(N)&:\quad c=0,\quad a=d=1,\\
\Gamma(N)&:\quad c=b=0,\quad a=d=1 .
\end{aligned}
$$

第一行中 $d$ 自动可逆，第二行中 $c=0,d=1$ 已蕴含 $a=1$。取相应的上半平面商得到

$$
\begin{aligned}
Y_0(N)(\mathbb C)&=\Gamma_0(N)\backslash\mathfrak H,\\
Y_1(N)(\mathbb C)&=\Gamma_1(N)\backslash\mathfrak H,\\
Y(N)(\mathbb C)&=\Gamma(N)\backslash\mathfrak H.
\end{aligned}
$$

子群的包含给出遗忘部分级结构的映射。为证明前两个商穷尽全部这类标记，并确定第三个商所占的分支，须验证模 $N$ 的基变换能够提升到整格上。

## 行列式一矩阵的提升

**引理 39.9** 对每个 $N\ge2$，约化同态 $\mathrm{SL}_2(\mathbb Z)\to\mathrm{SL}_2(R_N)$ 为满射。

**证明。** 给定行列式为一的剩余类矩阵，设其第一列为 $(a,c)^{\mathsf T}$。对每个 $\ell\mid N$ 的素数，$a,c$ 不同时模 $\ell$ 为零。若 $c\equiv0\pmod\ell$，则任取 $t$ 都有 $a+tc\not\equiv0\pmod\ell$。若 $c\not\equiv0$，则至多排除一个剩余类。由中国剩余定理，可同时选取 $t$ 使 $u=a+tc$ 在 $R_N$ 中为单位。

记

$$
U(s)=\begin{pmatrix}1&s\\0&1\end{pmatrix},
\qquad
V(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix}.
$$

先左乘 $U(t)$，再左乘 $V(-c/u)$，得到形如 $\left(\begin{smallmatrix}u&b'\\0&u^{-1}\end{smallmatrix}\right)$ 的矩阵。再左乘 $U(-ub')$ 消去右上角。余下的对角矩阵由以下恒等式分解。

$$
\begin{aligned}
W(u)&=U(u)V(-u^{-1})U(u)\\
 &=\begin{pmatrix}0&u\\-u^{-1}&0\end{pmatrix},\\
W(u)W(-1)&=\begin{pmatrix}u&0\\0&u^{-1}\end{pmatrix}.
\end{aligned}
$$

每个 $U(s),V(s)$ 都可通过选取 $s$ 的整数代表提升为行列式一的整矩阵，其逆也属同一类型。将上述分解按乘法次序提升即可。$\square$

映射 $\gamma\mapsto A_\gamma$ 交换两个对角元，仍遍历全部行列式一的整矩阵，故引理也适用于本章的列坐标约定。若 $aP_0+bQ_0$ 的阶为 $N$，由 $\gcd(a,b,N)=1$ 可解出 $ad-bc=1$ 于 $R_N$，将该点补成行列式一的基。这就证明每个恰为 $N$ 阶的点及每个阶为 $N$ 的循环子群都能由标准结构经基变换得到。

## 全级结构的连通分支

以 $(P_0,Q_0)$ 为参照，有序基写成

$$
(P,Q)=(P_0,Q_0)M,\qquad M\in\mathrm{GL}_2(R_N).
$$

记所有有序基的参数空间为 $Y^{\mathrm{all}}(N)$，而 $Y(N)$ 指包含标准标记的分支。

**定理 39.10** 复解析空间 $Y^{\mathrm{all}}(N)(\mathbb C)$ 的连通分支由 $\det M\in R_N^\times$ 分类，共有 $\varphi(N)$ 个。每一分支都同构于 $\Gamma(N)\backslash\mathfrak H$。

**证明。** 对每个 $M\in\mathrm{GL}_2(R_N)$ 取一份上半平面，参数 $\tau$ 表示带有基 $(P_0,Q_0)M$ 的环面。由命题 39.1，所有同构关系恰由

$$
(\gamma\tau,M)\sim(\tau,A_\gamma M)
$$

给出，其中右侧矩阵按模 $N$ 解释。由于 $\det A_\gamma=1$，行列式在取商后仍有定义，且在每份上半平面上为常数。它是到离散集 $R_N^\times$ 的连续映射，所以不同的行列式属于不同连通分支。

若 $\det M'=\det M$，则 $M'M^{-1}\in\mathrm{SL}_2(R_N)$。由引理 39.9，可取 $\gamma$ 使 $A_\gamma\equiv M'M^{-1}\pmod N$。于是这两份上半平面在取商后有相同的像，该像连通。固定 $M$ 后，保持它的条件为 $A_\gamma M=M$，即 $A_\gamma=I$ 于 $R_N$，对应子群恰为 $\Gamma(N)$。最后 $\operatorname{diag}(1,a)$ 对每个 $a\in R_N^\times$ 给出一个行列式为 $a$ 的基，故全部分支均出现。$\square$

关于模曲线的定义域、级结构及几何连通分支的约定，可对照 [Rouse、Sutherland、Zureick-Brown 等对模曲线的约定](https://jvoight.github.io/articles/RSZB-ellAdicImages-arxiv-7.pdf#page=9)。文献中使用 $Y(N)$ 时，须辨明是否已指定一个本原 $N$ 次单位根。

## 五级与二级结构的同构类数

**例 39.11** 令 $N=5$，固定一条 $j\ne0,1728$ 的复椭圆曲线。第一基向量有 $25-1=24$ 个选择。第二基向量必须避开第一向量张成的直线，故有 $25-5=20$ 个选择。全部有序基共 $480$ 组。指定一个非零行列式后，第一向量固定时第二向量的解集是沿第一向量方向的仿射直线，恰有五个元素。故每个行列式对应 $120$ 组基。

计算粗模空间上方的点数时，还应按原曲线的自同构取商。一般 $j$ 的自同构为 $\pm1$。乘以 $-1$ 固定每个循环子群，却把 $P$ 送到 $-P$，把有序基 $(P,Q)$ 送到 $(-P,-Q)$。由此得

| 级结构 | 固定曲线上的标记数 | 粗模空间中的同构类数 |
|---|---|---|
| 阶为五的循环子群 | $24/4=6$ | $6$ |
| 恰为五阶的点 | $24$ | $12$ |
| 行列式为一的有序基 | $120$ | $60$ |
| 任意有序基 | $480$ | $240$ |

尽管 $-I\notin\Gamma(5)$，第三行的同构类数仍为 $60$。这是因为 $\Gamma(5)$ 刻画保持既定标记的变换，而计算同构类还要比较两组不同的标记。乘以 $-1$ 正给出了 $(E,P,Q)$ 与 $(E,-P,-Q)$ 间的同构。

**例 39.12（Legendre 形）** 当 $N=2$ 时，三个非零挠点中任意两个不同的点构成基，第三个是它们的和。共有六组有序基，且乘以 $-1$ 逐点固定 $E[2]$。在三次方程上，非零二挠点是纵坐标为零的三个点。按所定次序排列三个根，通过横坐标的平移与伸缩使前两个根为 $0,1$，再适当伸缩纵坐标，得到 $\lambda\ne0,1$ 及

$$
\begin{aligned}
y^2&=x(x-1)(x-\lambda),\\
j&=256\frac{(1-\lambda+\lambda^2)^3}
 {\lambda^2(1-\lambda)^2}.
\end{aligned}
$$

为得到后一式，令 $x=X+(1+\lambda)/3$，$Y=2y$。展开可得

$$
\begin{aligned}
g_2&=\tfrac43(1-\lambda+\lambda^2),\\
g_3&=\tfrac4{27}(1+\lambda)(2-\lambda)(1-2\lambda),\\
g_2^3-27g_3^2&=16\lambda^2(1-\lambda)^2.
\end{aligned}
$$

代入定义 39.6 即得公式。交换前两个根使 $\lambda$ 变为 $1-\lambda$，交换后两个根使之变为 $1/\lambda$。由 $\lambda=3$ 出发得到 $3,-2,1/3,-1/2,2/3,3/2$ 六个不同参数，均有相同的 $j$。由 $\lambda=2$ 出发只有 $2,-1,1/2$ 三个参数，其 $j=1728$，与正方格的额外自同构一致。

## 循环同源与模方程

给定 $(E,C)$，其中 $C$ 是阶为 $N$ 的循环子群，可以遗忘 $C$ 得到 $E$，也可取商得到 $E/C$。这给出 $Y_0(N)$ 到 $Y(1)$ 的两个映射。若 $E=E_\tau$ 且 $C=\langle1/N\rangle$，则商环面对应的格为

$$
\Lambda'=\tfrac1N\mathbb Z+\mathbb Z\tau .
$$

将它乘以 $N$ 即得 $\mathbb Z+\mathbb Z N\tau$。所以两个映射在 $j$ 坐标中分别写成 $j(\tau)$ 与 $j(N\tau)$。自然映射 $E\to E/C$ 是核为 $C$ 的满全纯群同态，称为循环 $N$ 次同源。

当 $N=2$ 时，三个非零二挠点分别给出三个循环子群，对应的商环面参数可取

$$
2\tau,\qquad \frac{\tau}{2},\qquad \frac{1+\tau}{2}.
$$

第三个参数来自把 $(1+\tau)/2$ 加入格，因为从该向量的两倍减去一即得 $\tau$。当 $\tau=i$ 时，第一和第二参数通过 $S$ 相互转换，第三个格也与正方格相似。此时乘以 $i$ 交换前两个子群，故它们在粗模空间中本来就代表同一点。

**例 39.13（具有相同源与靶的不同同源）** 取 $\tau=(-1+i\sqrt{15})/4$。则 $\tau^2=-1-\tau/2$，所以

$$
-\frac{1}{\tau/2}=2\tau+1.
$$

故参数 $2\tau$ 和 $\tau/2$ 对应的商曲线有相同的 $j$。另一方面，若 $\alpha\Lambda_\tau=\Lambda_\tau$，比较基本平行四边形的面积得 $|\alpha|=1$。由 $\alpha\cdot1\in\Lambda_\tau$，写 $\alpha=m+n\tau$，则

$$
1=m^2-\tfrac12mn+n^2
 =(m-n/4)^2+\tfrac{15}{16}n^2 .
$$

因此 $n=0,\pm1$。逐个代入可知候选为 $\pm1,\pm\tau$，而 $\tau^2=-1-\tau/2\notin\Lambda_\tau$ 排除了 $\pm\tau$。于是自同构只有 $\pm1$，两者都逐点固定二挠点。前两个子群给出两个不同的粗模点，却有相同的有序坐标 $(j(E),j(E/C))$。

**定理 39.14（经典模方程，引用）** 对每个 $N\ge2$ 存在整系数二元多项式 $\Phi_N(X,Y)$，使两条复椭圆曲线之间存在以阶为 $N$ 的循环群为核的同源，当且仅当 $\Phi_N(j_1,j_2)=0$。

这里的二元模多项式与第 36 章的一元分圆多项式按变量数区分。以上三个二次商的计算可以写出关于 $Y$ 的三个一次因子的乘积，进一步证明其系数是 $j(\tau)$ 的整系数多项式需用模函数理论。参见 [Sutherland 第十九讲定理 19.17](https://math.mit.edu/classes/18.783/2025/LectureNotes19.pdf)和[第二十讲定理 20.3 及模空间一节](https://math.mit.edu/classes/18.783/2025/LectureNotes20.pdf#page=2)。例 39.13 说明，以两个 $j$ 不变量为坐标的平面模型可能把不同模点映到同一点。恢复光滑曲线时需借助正规化区分局部分支。

## 尖点、紧化与分支的算术标记

在 $\mathfrak H$ 的充分高处，若 $\operatorname{Im}\tau>1$，且 $\operatorname{Im}(\gamma\tau)>1$，则必有 $c=0$。事实上 $c\ne0$ 时，由虚部变换公式有 $\operatorname{Im}(\gamma\tau)\le1/(c^2\operatorname{Im}\tau)<1$。因此在 $Y(1)$ 的这一部分只需对整数平移取商。参数 $q=e^{2\pi i\tau}$ 将其识别为去心圆盘，补入 $q=0$ 即添入一个尖点。

对同余子群，将某个尖点移至无穷远后，稳定该尖点的变换在上半平面上以某个最小正宽度 $h$ 作平移。对应的局部参数为 $e^{2\pi i\tau/h}$。补入各尖点后分别得到紧化的模曲线 $X_0(N),X_1(N),X(N)$。尖点不对应通常的光滑复环面，以下关于挠点基的讨论限制在开模曲线 $Y$ 上。模问题的代数版本可参看 [Milne 的模函数讲义第八节](https://www.jmilne.org/math/CourseNotes/MF.pdf#page=99)。

本章已证明 $(P,Q)$ 与 $(P,2Q)$ 在五级全标记空间中属于不同连通分支。不过，复解析分支的数目并不能决定有理数域上的伽罗瓦作用。例如，取一条定义在 $\mathbb Q$ 上的曲线 $X$，分别考虑 $X$ 与四个有理点所成离散空间的乘积，以及 $X$ 与 $\Phi_5(Z)=0$ 所定义零维空间的乘积。取复点后，两者均为四个 $X(\mathbb C)$ 的不交并。前者的四个标记被伽罗瓦群逐个固定，后者的四个标记为本原五次单位根，伽罗瓦群通过 $U_5$ 置换它们。

为确定全级结构对应的是哪一种算术作用，必须从曲线方程及标记点本身构造一个能随系数变换的代数不变量。若

$$
P=\frac{a+b\tau}{N},\qquad Q=\frac{c+d\tau}{N}
\pmod{\Lambda_\tau},
$$

则本章的列坐标约定给出行列式 $ad-bc$。第 40 章将以 $\exp(2\pi i(ad-bc)/N)$ 为解析表达式，研究取值于单位根群的 Weil 配对，并说明它与伽罗瓦作用的相容性。

## 习题

**习题 39.1** 设 $\ell$ 为奇素数，$E$ 是满足 $j(E)\ne0,1728$ 的复椭圆曲线。分别求 $Y_0(\ell),Y_1(\ell),Y(\ell)$ 在 $j(E)$ 上方的粗模点数，其中 $Y(\ell)$ 指行列式为一的分支。求两次遗忘映射在该纤维上的原像数。

**习题 39.2** 设 $C=\langle1/N\rangle\subset E_\tau$。在 $E_\tau/C\simeq E_{N\tau}$ 的识别下写出商同源，构造相反方向的同源，使两种复合都是相应环面上的乘以 $N$ 映射，并确定后一同源的核。

## 习题解答

**解答 39.1** 在 $\mathbb F_\ell^2$ 中有 $\ell^2-1$ 个非零向量，每条直线有 $\ell-1$ 个非零向量，故循环子群共有 $\ell+1$ 个，且均被 $-1$ 保持。恰为 $\ell$ 阶的点按 $P\sim-P$ 配对，故有 $(\ell^2-1)/2$ 个同构类。给定非零的第一向量，行列式条件使第二向量落在一条有 $\ell$ 个点的仿射直线上，故按同时取负配对后有 $\ell(\ell^2-1)/2$ 个基的同构类。于是 $Y(\ell)\to Y_1(\ell)$ 的每个原像有 $\ell$ 个点，$Y_1(\ell)\to Y_0(\ell)$ 的每个原像有 $(\ell-1)/2$ 个点。两个除以二都使用了 $\ell$ 为奇数及原曲线只有 $\pm1$ 两个自同构。

**解答 39.2** 由 $N\Lambda_\tau\subseteq\Lambda_{N\tau}$，映射 $\phi:E_\tau\to E_{N\tau}$ 可写为 $z\mapsto Nz$，其核为 $\tfrac1N\Lambda_{N\tau}/\Lambda_\tau=\langle1/N\rangle$。反过来，$\Lambda_{N\tau}\subseteq\Lambda_\tau$，故恒等映射 $z\mapsto z$ 诱导 $\psi:E_{N\tau}\to E_\tau$。其核为 $\Lambda_\tau/\Lambda_{N\tau}$，由 $\tau\bmod\Lambda_{N\tau}$ 生成，阶为 $N$。两种复合均由 $z\mapsto Nz$ 诱导，分别给出相应环面上的乘以 $N$ 映射。
