# 判别式为负二十三的复乘点与希尔伯特类域

令

$$
F(T)=T^3-T-1 .
$$

模 $2$ 和模 $3$ 时，$F$ 均无根。模 $5$ 时只有根 $2$，模 $59$ 时有三个根 $4,13,42$。本章将证明对任一素数 $p\ne23$，$F$ 在 $\mathbb F_p$ 上有三个不同的根，当且仅当有整数 $x,y$ 满足

$$
p=x^2+xy+6y^2 .
$$

例如 $59=5^2+5\cdot2+6\cdot2^2$。有一个根和没有根的情形也可由同一个二次数域中的理想分解判定。

设 $L$ 为 $F$ 在 $\mathbb Q$ 上的分裂域。证明分为三个部分。首先，借助二次模方程识别三个复乘点，证明其 $j$ 不变量与 $F$ 的根生成同一个分裂域。其次，确定每个素理想的算术 Frobenius 在这三个点上的作用，从而证明一个显式的 Artin 互反同构。最后，利用整数环嵌入格的体积和最短向量估计，证明 $L$ 已包含基域的所有有限未分歧扩张。最后一部分不以一般类域论的存在定理为前提。

## 复环面的自同态与理想类

设 $E=\mathbb C/\Lambda$，其中 $\Lambda$ 为秩二格。由命题 39.1，保持原点的自同态在通用覆盖上由乘某个复数 $\alpha$ 给出，条件为 $\alpha\Lambda\subseteq\Lambda$。经复数伸缩，可设 $\Lambda=\mathbb Z+\mathbb Z\tau$，$\operatorname{Im}\tau>0$。若 $\alpha$ 为实数，由 $\alpha\cdot1\in\Lambda$ 即知 $\alpha\in\mathbb Z$。若 $\alpha$ 非实，则有整数 $a,b,c,d$ 满足

$$
\alpha=a+b\tau,\qquad
\alpha\tau=c+d\tau,\qquad b\ne0 ,
$$

消去 $\alpha$ 得

$$
b\tau^2+(a-d)\tau-c=0.
$$

因 $\tau$ 非实，此二次方程的判别式为负，故 $\mathbb Q(\tau)=\mathbb Q(\alpha)$ 是虚二次数域。在格基下，乘 $\alpha$ 的矩阵为整数矩阵，特征值为 $\alpha,\bar\alpha$。因此 $\alpha$ 是代数整数，且

$$
\deg[\alpha]=[\Lambda:\alpha\Lambda]=|\alpha|^2=\alpha\bar\alpha
$$

对非零 $\alpha$ 成立。具有非整数自同态的椭圆曲线称为具有复乘的椭圆曲线。

**命题 41.1（自同态环为整数环的复乘曲线）** 设 $K\subset\mathbb C$ 为虚二次数域，$\mathcal O$ 为其整数环。自同态环为 $\mathcal O$ 的复椭圆曲线同构类与 $\mathcal O$ 的理想类一一对应，具体为

$$
[\mathfrak a]\longleftrightarrow
 E_{\mathfrak a}=\mathbb C/\mathfrak a
 \longleftrightarrow j_{\mathfrak a}=j(\mathfrak a).
$$

**证明。** 任一非零分式理想 $\mathfrak a$ 都是复平面中的秩二格，且 $\mathcal O\mathfrak a\subseteq\mathfrak a$。若 $\alpha\mathfrak a\subseteq\mathfrak a$，取非零 $z\in\mathfrak a$，由 $\alpha=(\alpha z)/z$ 知 $\alpha\in K$。上面的整数矩阵论证给出 $\alpha\in\mathcal O$。

反过来，若自同态环为 $\mathcal O$，将格缩放为 $\mathbb Z+\mathbb Z\tau$。取非实的 $\alpha\in\mathcal O$，由 $\alpha=a+b\tau$ 得 $\tau\in K$。该格对 $\mathcal O$ 乘法封闭，清分母后即为整理想。两格给出同构曲线当且仅当相差一个非零复数倍。若两格均为 $K$ 中的分式理想，该倍数亦可由两个非零格点相除得到，故在 $K^\times$ 中。最后由命题 39.7 中 $j$ 不变量的分类得到第二个对应。$\square$

这些 $j$ 不变量给出模曲线 $Y(1)$ 上的复乘点。命题只讨论复同构类，尚未证明这些数的代数性及其 伽罗瓦作用。参见 [MIT 复乘讲义第十六讲定理 16.12](https://math.mit.edu/classes/18.783/2025/LectureNotes16.pdf#page=7) 和 [第十七讲的理想作用](https://math.mit.edu/classes/18.783/2025/LectureNotes17.pdf#page=6)。

## 整数环和类数

以下固定

$$
K=\mathbb Q(\sqrt{-23}),\qquad
\omega=\frac{1+\sqrt{-23}}2,\qquad
\mathcal O=\mathbb Z[\omega].
$$

约定 $\sqrt{-23}$ 的虚部为正。若 $\alpha\in K$ 为代数整数，由迹的整性可写成 $(a+b\sqrt{-23})/2$，其中 $a\in\mathbb Z,b\in\mathbb Q$。范数的整性给出 $23b^2\in\mathbb Z$，由 $23$ 无平方因子得 $b\in\mathbb Z$。再由 $a^2+23b^2\equiv0\pmod4$ 得 $a,b$ 同奇偶。反之，同奇偶即保证迹与范数均为整数。故 $\mathcal O$ 确为整数环，整基 $1,\omega$ 的判别式为 $-23$，并且

$$
\begin{aligned}
\omega^2-\omega+6&=0,\\
N(x+y\omega)&=x^2+xy+6y^2\\
 &=(x+y/2)^2+\frac{23}4y^2 .
\end{aligned}
$$

以下使用整数环中非零理想的唯一分解、分式理想的可逆性及范数乘法公式，参见 [MIT 代数数论第三讲](https://math.mit.edu/classes/18.785/2021fa/LectureNotes3.pdf) 和 [第六讲](https://math.mit.edu/classes/18.785/2021fa/LectureNotes6.pdf)。记 $\mathrm{Cl}(\mathcal O)$ 为非零分式理想群模主分式理想群。对非零整理想，$N\mathfrak a=|\mathcal O/\mathfrak a|$，主理想的范数为生成元域范数的绝对值。

**命题 41.2** $\mathrm{Cl}(\mathcal O)$ 为三阶循环群，其三个类可分别由 $\mathcal O$ 和下列两个素理想代表，

$$
\mathfrak p=(2,\omega),\qquad
\bar{\mathfrak p}=(2,\omega-1),\qquad
\mathfrak p\bar{\mathfrak p}=(2).
$$

**证明。** 给定非零整理想 $\mathfrak a$，在其格中选最短非零向量 $\alpha$。最短性保证该向量本原，可补成格基 $\alpha,\beta$。将 $\beta$ 减去适当的 $\alpha$ 的整数倍，使其在 $\alpha$ 方向上的投影长度至多为 $|\alpha|/2$。又 $|\beta|\ge|\alpha|$，故相对于第一基向量的高至少为 $\sqrt3|\alpha|/2$。从而

$$
\frac{\sqrt3}{2}\lvert\alpha\rvert^2
 \le \operatorname{area}(\mathfrak a)
 =\frac{\sqrt{23}}{2}N\mathfrak a .
$$

因 $(\alpha)\subseteq\mathfrak a$，理想 $(\alpha)\mathfrak a^{-1}$ 为整理想，范数至多为 $\sqrt{23/3}<3$。它代表 $\mathfrak a$ 的逆类。每个分式理想类都有整理想代表，取逆又是类群的双射，故只需考察范数为 $1$ 和 $2$ 的整理想。

范数为 $1$ 的只有 $\mathcal O$。范数为 $2$ 的商环为 $\mathbb F_2$，$\omega$ 的像只能是其最小多项式的根 $0,1$，恰好给出 $\mathfrak p,\bar{\mathfrak p}$。两理想互素且乘积范数为 $4$，故乘积为 $(2)$。

范数公式排除了范数为 $2$ 的元素，故 $\mathfrak p$ 非主。范数为 $4$ 的元素只有 $\pm2$，它们生成的理想为 $\mathfrak p\bar{\mathfrak p}$，所以 $\mathfrak p^2$ 非主。这又说明 $\mathfrak p$ 与其逆类不同。因而恰有三个理想类，$\mathfrak p$ 的类生成整个类群。$\square$

三个理想的格基可分别取 $(1,\omega),(2,\omega),(2,\omega-1)$。相应的上半平面参数依次为

$$
\omega,\qquad \frac{\omega}{2},\qquad
\frac{\omega-1}{2}.
$$

复共轭保持主类，交换两个非主类。

## 理想作用和同源的方向

对非零整理想 $\mathfrak b$ 定义

$$
T_{\mathfrak b}(j_{\mathfrak a})
  =j_{\mathfrak b^{-1}\mathfrak a}.
$$

逆理想的出现由商映射决定。确有

$$
\mathfrak a\subseteq\mathfrak b^{-1}\mathfrak a .
$$

因此复平面上的恒等映射诱导同源 $E_{\mathfrak a}\to E_{\mathfrak b^{-1}\mathfrak a}$。核为

$$
\mathfrak b^{-1}\mathfrak a/\mathfrak a
=\{z+\mathfrak a\mid\mathfrak b z\subseteq\mathfrak a\},
$$

即同时被所有 $\beta\in\mathfrak b$ 消去的点。由格指数或理想范数的乘法公式，核的阶为 $N\mathfrak b$。若范数为素数，则核为循环群，给出 $Y_0(N\mathfrak b)$ 上一个带有源曲线和目标曲线的同源。

由定义 $T_{\mathfrak b}T_{\mathfrak c}=T_{\mathfrak b\mathfrak c}$，且恰好主理想作用平凡。该作用自然延拓到分式理想。特别地，$T_{\mathfrak p}$ 在三个点上诱导循环

$$
j_{\mathcal O}\longmapsto j_{\bar{\mathfrak p}}
\longmapsto j_{\mathfrak p}\longmapsto j_{\mathcal O},
$$

而 $T_{\bar{\mathfrak p}}$ 给出逆循环。要确定哪一个循环对应于指定素理想的算术 Frobenius，还需把复同源与该处的约化联系起来。

## 两个三次多项式的分裂域

多项式 $F(T)=T^3-T-1$ 的有理根只能为 $\pm1$，直接代入排除，故 $F$ 不可约。其判别式为 $-4(-1)^3-27(-1)^2=-23$。三个根的两两差的乘积平方为判别式，奇置换使此乘积变号。于是 $K\subset L$。不可约性保证 伽罗瓦群在三根上传递，判别式非平方保证含有奇置换。因此

$$
\operatorname{Gal}(L/\mathbb Q)=S_3,\qquad
\operatorname{Gal}(L/K)=A_3 .
$$

特别地，$K$ 为 $L$ 的唯一二次子域。

考虑以下候选类多项式和变量变换，

$$
\begin{aligned}
H(X)&=X^3+AX^2+BX+C,\\
A&=3491750,\qquad B=-5151296875,\\
C&=12771880859375,\\
J(T)&=-616750-1084125T-820750T^2 .
\end{aligned}
$$

同一候选多项式可参见 [Sage 的复乘例表](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/cm.html)。下面直接作代数验证，不以其生成方式为依据。

**引理 41.3** 若 $F(t)=0$，则 $H(J(t))=0$ 且 $\mathbb Q(J(t))=\mathbb Q(t)$。因此 $H$ 不可约，并与 $F$ 有相同的分裂域。

**证明。** 在 $\mathbb Q[T]/(F)$ 中以 $1,t,t^2$ 为基，将元素写为系数三元组。由 $t^3=t+1$，乘 $t$ 的线性变换为 $S(r,s,u)=(u,r+u,s)$。乘 $J(t)$ 的变换为 $-616750I-1084125S-820750S^2$。按 Horner 法依次计算，得到

| 元素 | 常数项 | $t$ 的系数 | $t^2$ 的系数 |
|---|---|---|---|
| $J(t)+A$ | $2875000$ | $-1084125$ | $-820750$ |
| $(J(t)+A)J(t)+B$ | $1283640625$ | $4996468750$ | $-4501109375$ |
| $H(J(t))$ | $0$ | $0$ | $0$ |

因 $1,t,t^2$ 线性无关，$J(t)\notin\mathbb Q$。扩张次数 $[\mathbb Q(t):\mathbb Q]=3$ 为素数，故中间域 $\mathbb Q(J(t))$ 必等于 $\mathbb Q(t)$。这证明 $H$ 不可约。对 $F$ 的三个共轭根分别应用，$J(t)$ 的三个共轭值互异，生成域的合成也相同。$\square$

## 二次模方程与复乘域的识别

**定理 41.4** 上述 $H$ 是判别式 $-23$ 的希尔伯特类多项式，即

$$
H(X)=\prod_{[\mathfrak a]\in\mathrm{Cl}(\mathcal O)}
 (X-j_{\mathfrak a}).
$$

**证明。** 记 $H$ 的三个根为 $j_1,j_2,j_3$。令 $s=X+Y,v=XY$，写二次模方程为 $\Phi_2(X,Y)=P(s,v)$，其中

$$
\begin{aligned}
P(s,v)={}&s^3-3sv-v^2+1488sv\\
 &-162000(s^2-2v)+40773375v\\
 &+8748000000s-157464000000000.
\end{aligned}
$$

由定理 39.14，$\Phi_2(X,Y)=0$ 当且仅当相应两条复椭圆曲线之间存在二次同源。具体系数参见 [Sutherland 第二十讲例 20.8](https://math.mit.edu/classes/18.783/2025/LectureNotes20.pdf#page=3)。

取第三个根为 $z$，另两根的和与积由 Viète 公式分别为 $-A-z$ 和 $B+Az+z^2$。直接展开得整数多项式恒等式

$$
\begin{aligned}
&P(-A-z,B+Az+z^2)\\
&\qquad=-(z+3493236)H(z).
\end{aligned}
$$

两侧次数至多为 $4$，也可在 $0,1,2,3,4$ 五点代入验证。令 $z$ 遍历三个根，得曲线两两之间均有二次同源。

为每个 $j_i$ 选定义于 $\mathbb Q(j_i)$ 的椭圆曲线模型 $E_i$，并在 $\overline{\mathbb Q}$ 上选取二次同源

$$
E_1\xrightarrow{\phi_1}E_2
 \xrightarrow{\phi_2}E_3
 \xrightarrow{\phi_3}E_1 .
$$

这一步使用有限子群的商构造。二阶挠点的坐标为代数数，故可在代数闭域 $\overline{\mathbb Q}$ 上构造商及商映射，再由 $j$ 不变量相同选取商曲线与目标曲线之间的同构。参见 [MIT 椭圆曲线第五讲定理 5.11](https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf#page=5) 和 [第十七讲的格子解释](https://math.mit.edu/classes/18.783/2025/LectureNotes17.pdf#page=7)。

复合 $\alpha=\phi_3\phi_2\phi_1$ 是 $E_1$ 的自同态，次数为 $8$。整数乘法的次数为平方数，故 $\alpha$ 给出复乘。仍用 $\alpha$ 表示它在原点切线上的乘数。由复环面的描述，乘数唯一决定自同态，且 $K'=\mathbb Q(\alpha)$ 为虚二次数域。

先证

$$
\ker\alpha\cap E_1[2]=\ker\phi_1 .
$$

$E_1[2]$ 在 $\phi_1$ 下的像为 $E_2[2]$ 中的二元子群。若它是 $\ker\phi_2$，则 $\phi_2\phi_1$ 的核是整个 $E_1[2]$，商曲线与 $E_1$ 同构，因为乘二映射也给出这一商。这与 $j_3\ne j_1$ 矛盾。因此 $\phi_2$ 在该像上单射，所得二元子群必为 $\phi_2(E_2[2])$。若后者等于 $\ker\phi_3$，同理将有 $j_1=j_2$。所以整个复合将四个二阶挠点映到两个点，核与 $E_1[2]$ 的交正是 $\ker\phi_1$。

假设 $K'\ne K$。因 $K$ 是 $L$ 中唯一的二次子域，$K'\not\subset L$。写 $K'=\mathbb Q(\sqrt d)$，则 $LK'$ 中每个元素唯一写成 $u+v\sqrt d$，$u,v\in L$。取 $L$ 上固定 $j_1$、互换 $j_2,j_3$ 的换位，只作用于 $u,v$ 即延拓到 $LK'$，且逐点固定 $K'$。再将它延拓到 $\overline{\mathbb Q}$，记作 $\sigma$。

由于 $E_1$ 的方程定义于 $\mathbb Q(j_1)$，它在 $\sigma$ 下不变。自同态在原点的微分由代数公式给出，故 $\sigma(\alpha)$ 的切线乘数仍为 $\alpha$。在特征零的复环面上，这说明自同态本身不变。由已经证明的核等式，$\sigma$ 保持 $\ker\phi_1$，因此也保持商 $E_1/\ker\phi_1$ 的 $j$ 不变量。这要求 $\sigma(j_2)=j_2$，与所选换位矛盾。故 $K'=K$。

最后，$\alpha$ 为 $K$ 中的代数整数，写成 $x+y\omega$，且 $N(\alpha)=8$。若 $y=0$，则 $8$ 为完全平方数。若 $|y|\ge2$，范数至少为 $23$。因此 $y=\pm1$，从而 $\mathbb Z[\alpha]=\mathcal O$。任一其他自同态的切线乘数也属于 $K$，因为格基参数 $\tau$ 已由非实乘数确定在 $K$ 中。结合整性便知 $\operatorname{End}(E_1)=\mathcal O$。轮换三条曲线的起点，得到同样的结论。由命题 41.1 和 41.2，这三条互不同构的曲线穷尽了所有这样的复乘同构类。$\square$

这一证明先由 $F$ 确定分裂域，再由二次模方程和核的 伽罗瓦稳定性识别复乘域。至此尚未使用一般复乘互反律。

## 分歧与算术 Frobenius

**命题 41.5** 扩张 $L/K$ 是处处未分歧的三次循环扩张。位于 $23$ 上方的 $K$ 的素理想在 $L/K$ 中完全分裂。

**证明。** 对 $p\ne23$，$F$ 的判别式为 $p$ 进单位，三个代数整数根在 $L$ 中任一 $p$ 上方素理想处的约化互异。惯性群逐一固定三根，因而平凡。

在 $23$ 处，

$$
F(T)\equiv(T-3)(T-10)^2\pmod{23}.
$$

固定 $L$ 中上方一处。分解群在剩余域上固定素域，故必固定唯一约化到 $3$ 的根。分解群的阶至多为 $2$。另一方面，$(23)=(\sqrt{-23})^2$，且 $(\sqrt{-23})$ 的理想范数为 $23$，所以 $K/\mathbb Q$ 在 $23$ 处分歧。由塔中分歧指数的乘法性，惯性群的阶至少为 $2$。于是分解群就是由一个换位生成的二阶群。它与 $A_3=\operatorname{Gal}(L/K)$ 的交平凡，故相对分解群平凡。又 $K$ 无实处，结论成立。$\square$

这里使用的分解群、惯性群和塔中的限制关系见 [MIT 代数数论第七讲](https://math.mit.edu/classes/18.785/2021fa/LectureNotes7.pdf#page=6)。对 $K$ 的每个非零素理想 $\mathfrak q$，记相对算术 Frobenius 为 $\sigma_{\mathfrak q}$，它在剩余域上作用为 $N\mathfrak q$ 次幂。由于 $A_3$ 可交换，该元素与上方素理想的选择无关。

若有理素数 $p$ 在 $K$ 中惰性，则 $\mathfrak q=(p)$，$N\mathfrak q=p^2$。有理素数处的 Frobenius 在 $K$ 上非平凡，故在 $S_3$ 中为一个换位。相对 Frobenius 是该换位的平方，等于恒等，与主理想 $(p)$ 的作用一致。在 $23$ 上方，由命题 41.5 知 Frobenius 也平凡，对应素理想 $(\sqrt{-23})$ 同样为主。剩下的情形是 $(p)=\mathfrak q\bar{\mathfrak q}$，两个素理想的范数均为 $p$。这时只知道有理素数的分解型还不足以确定对应的循环方向。

## 分裂素数处的良约化

**引理 41.6** 若 $p$ 在 $K$ 中分裂，则在 $L$ 中任一 $p$ 上方的素理想处，三个 $j_i$ 的约化互异，且均异于 $0$ 和 $1728$ 的约化。每个 $E_i$ 均可取在这些地方良约化的模型。

**证明。** 对 $H$ 用三次多项式判别式公式并代入 $0,1728$，有

$$
\begin{aligned}
\operatorname{disc}(H)&=-5^{18}7^{12}11^4\,17^2\,19^2\,23,\\
H(0)&=5^9\,11^3\,17^3,\\
H(1728)&=7^6\,11^4\,19^2\,23 .
\end{aligned}
$$

在 $5,7,11,17,19$ 处，$-23$ 的剩余依次为 $2,5,10,11,15$。这些剩余在相应素域中均为非平方，故五个素数都在 $K$ 中惰性。素数 $23$ 分歧。因此每个分裂素数均不整除上述三个整数。根差乘积以及各根与 $0,1728$ 的差的乘积都是局部单位，故各个差也都是单位。

对每个根 $j$ 取 Weierstrass 模型

$$
y^2+xy=x^3-\frac{36}{j-1728}x-\frac{1}{j-1728}.
$$

代入一般不变量公式得

$$
c_4=\frac{j}{j-1728},\qquad
\Delta=\frac{j^2}{(j-1728)^3},\qquad
\frac{c_4^3}{\Delta}=j .
$$

这里 $\Delta$ 是曲线判别式。分裂素数上方各处系数均局部整，且判别式为单位，故约化光滑。该模型保留了 $xy$ 项，也适用于 $p=2,3$。参见 [Silverman《椭圆曲线算术》第三章第一节](https://www.dma.ens.fr/~benoist/refs/Silverman.pdf#page=65)。$\square$

下节还使用两条关于同源的标准结果。其一，若两条椭圆曲线具有良约化，则在共同的有限扩域上定义的同源延拓到相应的光滑椭圆曲线模型，约化仍为同源，次数保持。复合和原点微分与约化相容。可参见 [Bisson 论文第 III 章命题 1.7](https://gaati.org/bisson/res/thesis.pdf#page=64) 及 [Silverman《椭圆曲线算术进阶》第二章](https://doi.org/10.1007/978-1-4612-0851-8)。

其二，在特征 $p$ 的代数闭域上，次数与 $p$ 互素的同源可分，原点微分非零。次数为 $p$ 且微分为零的同源纯不可分，分解为相对 Frobenius 后接同构。相对 Frobenius 的目标曲线由系数取 $p$ 次幂得到，其 $j$ 不变量为原 $j$ 的 $p$ 次幂。见 [MIT 椭圆曲线第五讲推论 5.4](https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf#page=3) 和 [第六讲中次数为特征的情形](https://math.mit.edu/classes/18.783/2025/LectureNotes6.pdf#page=4)。

## 微分与理想作用的方向

**定理 41.7（显式 Frobenius 作用）** 对 $\mathcal O$ 的任一非零素理想 $\mathfrak q$ 及任一非零分式理想 $\mathfrak a$，有

$$
\sigma_{\mathfrak q}(j_{\mathfrak a})
 =j_{\mathfrak q^{-1}\mathfrak a}.
$$

**证明。** 惰性素数与 $23$ 上方的情形已由命题 41.5 及其后的讨论得到。设 $(p)=\mathfrak q\bar{\mathfrak q}$ 分裂。固定 $\mathfrak q$，考虑由格包含 $\mathfrak a\subseteq\mathfrak q^{-1}\mathfrak a$ 诱导的 $p$ 次同源 $\phi_{\mathfrak q}$。选取 $\beta\in\mathcal O$ 使

$$
\beta\in\mathfrak q,\qquad
\beta\notin\mathfrak q^2,\qquad
\beta\notin\bar{\mathfrak q}.
$$

可在 $\mathfrak q^2$ 处指定 $\mathfrak q/\mathfrak q^2$ 中任一非零类，在 $\bar{\mathfrak q}$ 处指定 $1$，再用中国剩余定理。于是 $v_p(N(\beta))=1$，且 $\beta\mathfrak q^{-1}\mathfrak a\subseteq\mathfrak a$。乘 $\beta$ 的自同态因而分解为

$$
E_{\mathfrak a}
 \xrightarrow{\phi_{\mathfrak q}}
 E_{\mathfrak q^{-1}\mathfrak a}
 \xrightarrow{\psi}E_{\mathfrak a}.
$$

第一段在复平面上由恒等映射给出，第二段由乘 $\beta$ 给出。第二段的次数为 $N(\beta)/p$，与 $p$ 互素。两段同源的核均由挠点组成，商及与所选模型之间的同构可在代数数上定义。必要时将所有系数添入含 $L$ 的有限扩域，并选取其在 $\mathfrak q$ 上方的一处作约化。

复合自同态的原点微分为乘 $\beta$。从复环面改用代数模型只改变一维切空间的基，故其乘数不变。约化后 $\beta$ 为零，第二段同源因次数与 $p$ 互素而微分非零，所以第一段同源的微分必须为零。它的次数仍为 $p$，故其约化的目标曲线与源曲线的 Frobenius 扭转同构。记所选地方在 $L$ 上对应的素理想为 $\mathfrak Q$，得

$$
j_{\mathfrak q^{-1}\mathfrak a}
 \equiv j_{\mathfrak a}^{\,p}
 \equiv \sigma_{\mathfrak q}(j_{\mathfrak a})
 \pmod{\mathfrak Q},
$$

最后一个同余来自数域的算术 Frobenius，使用了 $N\mathfrak q=p$。首末两项均为 $H$ 的根，而引理 41.6 已证这些根在 $\mathfrak Q$ 处约化互异，故两项在特征零中相等。$\square$

指定素理想的作用方向由 $\beta$ 的局部条件确定。换成 $\bar{\mathfrak q}$ 时，原 $\beta$ 的约化为单位，原来的微分论证不能再适用。互换两处的条件重新选择乘子，所得理想作用恰为逆作用。

## Artin 映射及三次方程的分解型

**推论 41.8（本例的互反同构）** 对非零分式理想定义

$$
\operatorname{Art}_{L/K}(\mathfrak b)
 =\prod_{\mathfrak q}
 \sigma_{\mathfrak q}^{v_{\mathfrak q}(\mathfrak b)} .
$$

则该映射诱导同构

$$
\mathrm{Cl}(\mathcal O)
 \xrightarrow{\ \sim\ }\operatorname{Gal}(L/K).
$$

**证明。** 乘积只有有限个非平凡因子，因 $\operatorname{Gal}(L/K)$ 可交换而定义了群同态。由定理 41.7 及理想作用的乘法性，

$$
\operatorname{Art}_{L/K}(\mathfrak b)(j_{\mathfrak a})
 =j_{\mathfrak b^{-1}\mathfrak a}.
$$

主分式理想固定所有 $j_{\mathfrak a}$，而三个根生成 $L$，故主分式理想属于核。反之，只要固定 $j_{\mathcal O}$，由命题 41.1 即得 $\mathfrak b^{-1}$ 属于主类。故核恰为全部主分式理想。$\mathfrak p$ 的像为一个三循环，因而满射。$\square$

例如取 $\mathfrak r=(3,\omega)$。其范数为 $3$，且 $\omega\in\mathfrak p\cap\mathfrak r$。因两个理想互素且 $N(\omega)=6$，有

$$
(\omega)=\mathfrak p\mathfrak r,\qquad
\sigma_{\mathfrak p}\sigma_{\mathfrak r}=1 .
$$

素数 $2,3$ 在 $F$ 上都给出无根的约化。选取 $\mathfrak p,\mathfrak r$ 后，两个 Frobenius 为反向的三循环。若改取 $\bar{\mathfrak r}$，则两个三循环同向。这里使用了具体素理想，单独的有理素数分解型不含这一方向信息。

**推论 41.9** 若 $p\ne23$，则 $F$ 在 $\mathbb F_p$ 中的根数由下表确定。

| $p$ 在 $K$ 中的分解 | 有理素数 Frobenius 的置换类型 | 根数 |
|---|---|---|
| 惰性 | 换位 | $1$ |
| 分裂且两素理想均非主 | 三循环 | $0$ |
| 分裂且两素理想均为主 | 恒等 | $3$ |

**证明。** 当 $p\ne23$ 时，$F$ 的三个根约化互异，恰在 $\mathbb F_p$ 中的根是 $p$ 次幂映射的不动点。若 $p$ 惰性，有理素数 Frobenius 为换位。若 $p$ 分裂，剩余次数为 $1$，故选定上方一处后，有理素数 Frobenius 等于相应的 $\sigma_{\mathfrak q}$。推论 41.8 表明它为恒等当且仅当 $\mathfrak q$ 为主理想。计数各类型的不动点即得表中结论。$\square$

分裂素理想 $\mathfrak q$ 的主生成元必有范数 $p$。反之，范数为 $p$ 的元素生成指数为素数的理想，故其为范数 $p$ 的主素理想。结合范数公式即得本章开头的二次型表示判据。排除 $23$ 是因为此处有重根，不能再按三个互异根的不动点计数。

## 未分歧扩张的根判别式

互反同构本身确定了 $L/K$ 的群及其理想作用。为了证明它在未分歧扩张中的极大性，以下另行估计任意有限未分歧扩张 $M/K$ 的次数。令 $m=[M:K]$。由判别式塔公式，

$$
\lvert D_M\rvert
 =\lvert D_K\rvert^m
    N_{K/\mathbb Q}(\mathfrak d_{M/K})
 =23^m .
$$

其中 $\mathfrak d_{M/K}$ 为相对判别式理想，未分歧性使它等于单位理想。故 $[M:\mathbb Q]=2m$，根判别式为 $|D_M|^{1/(2m)}=\sqrt{23}$。参见 [MIT 代数数论第十二讲命题 12.28 及其后说明](https://math.mit.edu/classes/18.785/2021fa/LectureNotes12.pdf#page=10)。

因为 $M$ 包含虚二次域，其嵌入分为 $m$ 对复共轭嵌入。每对取一个代表 $\sigma_j$，将 $\mathcal O_M$ 嵌入实 $2m$ 维空间，

$$
x\longmapsto
 \sqrt2\bigl(\sigma_1x,\ldots,\sigma_mx\bigr)
 \in\mathbb C^m .
$$

记像格为 $\Lambda_M$。它的余体积为 $\sqrt{|D_M|}$。事实上，取一组整基，全体嵌入组成的矩阵的行列式平方即为判别式。每对共轭行换成实部与虚部，行列式的绝对值除以 $2$，再将两行分别乘 $\sqrt2$，恰好恢复原值。对 $x\in\mathcal O_M\setminus\{0\}$，其绝对范数至少为 $1$。由算术平均与几何平均不等式，

$$
2\sum_{j=1}^m\lvert\sigma_jx\rvert^2
 \ge 2m\left(\prod_{j=1}^m
 \lvert\sigma_jx\rvert^2\right)^{1/m}
 \ge 2m .
$$

所以任意两个不同格点之间的距离至少为 $\sqrt{2m}$。关于此格构造可参见 [MIT 代数数论第十四讲](https://math.mit.edu/classes/18.785/2021fa/LectureNotes14.pdf#page=4)。

## Blichfeldt 估计与扩张次数

**引理 41.10** 若实 $2m$ 维格 $\Lambda$ 的非零向量长度均不小于 $\sqrt{2m}$，则

$$
\operatorname{covol}(\Lambda)\ge\frac{(\pi m)^m}{(m+1)!}.
$$

**证明。** 采用 [Blichfeldt 的球堆积估计方法](https://www.math.u-szeged.hu/~vigvik/preprints/blichfeldt.pdf#page=4)，定义径向函数

$$
h(r)=\max(0,1-r^2/m).
$$

先证对每个 $y\in\mathbb R^{2m}$ 有 $\sum_{x\in\Lambda}h(\|x-y\|)\le1$。将 $y$ 平移至原点，以 $x_1,\ldots,x_k$ 记平移后范数小于 $\sqrt m$ 的格点。若 $k=0$，结论显然。若 $k>0$，由两两距离的下界和平方展开，

$$
\begin{aligned}
mk(k-1)
 &\le\sum_{i<j}\lVert x_i-x_j\rVert^2\\
 &=k\sum_i\lVert x_i\rVert^2
   -\left\lVert\sum_i x_i\right\rVert^2\\
 &\le k\sum_i\lVert x_i\rVert^2 .
\end{aligned}
$$

除以 $k$ 得 $\sum_i\|x_i\|^2\ge m(k-1)$，故所求和至多为 $k-(k-1)=1$。

在格的基本域上积分。各项平移后的积分域铺满全空间，得到

$$
\operatorname{covol}(\Lambda)\ge
\int_{\mathbb R^{2m}}h(\|y\|)\,dy .
$$

实 $2m$ 维半径 $R$ 球的体积为 $\pi^mR^{2m}/m!$，可对最后一个复坐标按半径积分归纳得到。对 $0\le t<1$，函数值超过 $t$ 的区域是半径 $\sqrt{m(1-t)}$ 的球。因此上式右端为

$$
\int_0^1\frac{\pi^m m^m(1-t)^m}{m!}\,dt
=\frac{(\pi m)^m}{(m+1)!}.
$$

$\square$

**推论 41.11** 每个有限未分歧扩张 $M/K$ 均有 $[M:K]\le8$，无需假设扩张为 伽罗瓦扩张。

**证明。** 对 $\Lambda_M$ 使用引理 41.10，得

$$
23^{m/2}\ge\frac{(\pi m)^m}{(m+1)!},
\qquad
\sqrt{23}\ge\frac{\pi m}{((m+1)!)^{1/m}} .
$$

对 $m\ge9$，有

$$
(m+1)!<(3m/5)^m .
$$

起点为 $10!<(27/5)^9$。右端从 $m$ 增至 $m+1$ 时的比值为

$$
\frac{3(m+1)}5(1+1/m)^m
 \ge\frac{6(m+1)}5>m+2 .
$$

而左端只增加 $m+2$ 倍，故归纳成立。这将推出 $\sqrt{23}>5\pi/3>5$，矛盾。$\square$

## 二次扩张的排除与极大性

**引理 41.12** $K$ 没有非平凡的未分歧二次扩张。

**证明。** 设 $K(\sqrt u)/K$ 未分歧。对任一有限素理想 $\mathfrak q$，在上方一处的规范化赋值限制到 $K$ 时不改变原赋值。由于 $u$ 在扩域中为平方，故 $v_{\mathfrak q}(u)$ 必为偶数。因此有分式理想 $\mathfrak a$ 使

$$
(u)=\mathfrak a^2 .
$$

由类群阶为 $3$，$[\mathfrak a]^2=1$ 蕴含 $[\mathfrak a]=1$。写 $\mathfrak a=(v)$，则 $u/v^2$ 是单位。范数公式表明本域的单位只有 $\pm1$，故非平凡情形只可能为 $K(\mathrm i)$。

素数 $2$ 在 $K$ 中分裂，上方两处的完备化均为 $\mathbb Q_2$。而 $\mathrm i-1$ 满足 $X^2+2X+2=0$，这是 $2$ 进 Eisenstein 多项式，给出完全分歧二次扩张。也可由 $(\mathrm i-1)^2=-2\mathrm i$ 直接看出，未分歧时右端赋值为 $1$，左端赋值却是偶数。矛盾。$\square$

**定理 41.13** $L$ 是 $K$ 的希尔伯特类域。更强地，$K$ 的任一有限未分歧扩张都包含于 $L$。

**证明。** 先设 $U/K$ 为有限未分歧阿贝尔扩张，取 $M=UL$。限制到两个子域给出 伽罗瓦群向相应两群直积的嵌入，故 $M/K$ 仍为阿贝尔扩张。它仍未分歧，因为在每个有限处，两个未分歧局部扩张都包含于一个次数为两者次数公倍数的未分歧扩张中。参见 [局部未分歧扩张与剩余域扩张的对应](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf#page=6)。

因 $L\subseteq M$，次数 $m$ 为 $3$ 的倍数。推论 41.11 表明只能为 $3$ 或 $6$。若为 $6$，则群有一个指数为 $2$ 的子群，其固定域是未分歧二次扩张，与引理 41.12 矛盾。故 $m=3$，$M=L$，即 $U\subseteq L$。结合命题 41.5，$L$ 为最大未分歧阿贝尔扩张。

对任意有限未分歧扩张，取它在 $K$ 上的全部共轭域与 $L$ 的合成域 $M$。各共轭仍未分歧，故 $M/K$ 是未分歧的 伽罗瓦扩张。次数仍只能为 $3$ 或 $6$。若为 $6$，群限制到 $L$ 满射到三阶群。取一个映到生成元的元素，它的阶为 $3$ 或 $6$，在后一情形取平方即得三阶元素。因而仍有指数为 $2$ 的子群，同样矛盾。于是 $M=L$，原扩张也包含于 $L$。$\square$

## 三个复乘点上的相对置换代价

最后把互反等式写成第 31 章的张量极值条件。固定三个复乘点的共同标记，令 $P_\pi e_i=e_{\pi(i)}$。在 $\mathbb F_2$ 上取 $f=I-P_\pi$，以 $B(f)$ 表示定义 31.6 中置于单位正三角形上的三点张量。由 [A01 定理 1.1](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3) 所导出的推论 31.9，在定义 31.8 的两类误差下，若 $\pi$ 有 $s$ 个循环，则

$$
c(\pi)=\mathscr C(B(I-P_\pi))=3+\frac{3-s}{2}.
$$

这是因为不动向量恰在每一循环上取常值。恒等置换的代价为 $3$，两个三循环的代价都为 $4$。单个代价及其二倍的奇偶性均不能区分两个方向。

记 $T=T_{\mathfrak p}$，用 $1,T,T^2$ 作为三个参考作用。对 $\sigma\in\operatorname{Gal}(L/K)$ 计算相对代价，得到

| $\sigma$ | $c(\sigma)$ | $c(T^{-1}\sigma)$ | $c(T^{-2}\sigma)$ |
|---|---|---|---|
| $1$ | $3$ | $4$ | $4$ |
| $T$ | $4$ | $3$ | $4$ |
| $T^2$ | $4$ | $4$ | $3$ |

给定 $\mathfrak b$，由格的商作用得到 $T_{\mathfrak b}$，由各素理想的 Frobenius 相乘得到 $\sigma=\operatorname{Art}_{L/K}(\mathfrak b)$。因代价恰为 $3$ 当且仅当相对置换为恒等，本例的互反等式等价于

$$
\mathscr C\left(
 B(I-P_{T_{\mathfrak b}^{-1}\sigma})
 \right)=3 .
$$

若只在理想类标记一侧交换两个非主类，同时保持算术一侧的标记不动，则对 $\mathfrak b=\mathfrak p$，两边的循环类型和单独代价都不变，相对代价却由 $3$ 变为 $4$。共同标记的正确性由定理 41.7 中的微分约化和根的可分辨性确定。极大性则来自整数环格的密度估计及未分歧二次扩张的排除。上述张量极值条件使用了这两个已辨认的作用，本身没有构造类域。

本章所用的判别式使得三个复乘点和二次同源已经足以识别复乘域，根判别式又足够小，可以从格的体积得到严格的次数限制。一般判别式下，这两项数值条件未必成立。证明只调用了理想与分歧的基本算术、复环面的代数化、模方程、同源商及良约化的性质，没有调用一般复乘主定理、一般类域论的存在定理或素理想密度定理。

## 习题

**习题 41.1** 求所有范数为 $8$ 的 $\mathcal O$ 中元素。判断哪些生成 $\mathfrak p^3$，哪些生成 $\bar{\mathfrak p}^3$。由此给出复合同源在两种循环方向下的切线乘数，允许相差单位。

**习题 41.2** 对 $p=59$，由二次型表示写出两个范数为 $59$ 的主素理想，并分别确定 $\omega$ 在两个剩余域中的像。验证 $F$ 在 $\mathbb F_{59}$ 上的三个根，并说明在 $K$ 上两处的算术 Frobenius。

## 习题解答

**解答 41.1** 范数公式迫使 $y=\pm1$。取 $y=1$ 得 $x^2+x-2=0$，故全部解为 $\pm(1+\omega),\pm(\omega-2)$。模 $\mathfrak p$ 时 $\omega=0$，模 $\bar{\mathfrak p}$ 时 $\omega=1$。于是 $\omega-2$ 只在 $\mathfrak p$ 处被 $2$ 上方的素理想整除，$1+\omega$ 只在 $\bar{\mathfrak p}$ 处如此。由范数可知

$$
(\omega-2)=\mathfrak p^3,\qquad (1+\omega)=\bar{\mathfrak p}^3.
$$

沿 $T_{\mathfrak p}$ 连续三次取商，格从 $\mathfrak a$ 变为 $(\omega-2)^{-1}\mathfrak a$。乘 $\omega-2$ 将它同构回原格，所得复合的切线乘数为 $\omega-2$，改变同构只差单位 $\pm1$。逆方向同理得到 $1+\omega$，二者互为共轭后再差一个负号。

**解答 41.2** 有 $59=N(5+2\omega)$，共轭元为 $7-2\omega$。故两个素理想为 $(5+2\omega)$ 和 $(7-2\omega)$，其中 $\omega$ 的剩余依次为 $-5/2\equiv27$ 和 $7/2\equiv33\pmod{59}$。两者相异，且都满足 $\omega^2-\omega+6=0$。直接相乘得 $F(T)\equiv(T-4)(T-13)(T-42)\pmod{59}$。两素理想均为主，故在 $L/K$ 中的算术 Frobenius 都是恒等。
