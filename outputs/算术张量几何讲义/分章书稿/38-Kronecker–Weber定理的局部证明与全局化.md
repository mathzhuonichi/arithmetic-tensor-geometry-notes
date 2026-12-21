# 第 38 章　Kronecker–Weber 定理的局部证明与全局化

## 38.1　阿贝尔扩张的分圆嵌入问题

设 $\zeta$ 为本原五次单位根，$x=\zeta+\zeta^{-1}$。由 $1+\zeta+\zeta^2+\zeta^3+\zeta^4=0$ 有

$$
x^2+x-1=0,\qquad (2x+1)^2=5.
$$

同样，$(\zeta_8+\zeta_8^{-1})^2=2$。因此 $\mathbb Q(\sqrt2,\sqrt5)\subseteq\mathbb Q(\zeta_{40})$。由第 36 章的伽罗瓦群计算，任一分圆域的中间域都是有理数域的阿贝尔扩张。反方向由以下定理给出。

**定理 38.1（Kronecker–Weber）** 设 $K/\mathbb Q$ 为有限伽罗瓦扩张，且 $\operatorname{Gal}(K/\mathbb Q)$ 为阿贝尔群。则存在正整数 $m$ 使

$$
K\subseteq\mathbb Q(\zeta_m).
$$

本章给出一个不依赖一般类域存在定理的证明。首先在每个局部域 $\mathbb Q_p$ 上给定正整数 $N$，要求伽罗瓦群的指数整除 $N$，并估计相应阿贝尔扩张的次数。然后构造达到该次数上界的分圆子域。指数整除 $N$ 的阿贝尔扩张在合成下封闭，因此达到上界的域必包含所有满足相同指数限制的扩张。最后返回数域，用分歧指数控制全局次数。这个步骤将说明为什么局部构造中出现的未分歧扩张不必全部并入最后的全局分圆域。

## 38.2　局部域的分歧指数与惯性群

设 $L/\mathbb Q_p$ 是有限扩张。以 $v_L(L^\times)=\mathbb Z$ 规范化赋值，取 $v_L(\pi)=1$ 的元素 $\pi$，称为素元。写

$$
p=u\pi^e,\qquad v_L(u)=0.
$$

其中 $e=v_L(p)$ 称为分歧指数。整数环 $\mathcal O_L=\{x:v_L(x)\ge0\}$ 的极大理想为 $(\pi)$。剩余域 $k_L=\mathcal O_L/(\pi)$ 有 $p^f$ 个元素，称 $f=[k_L:\mathbb F_p]$ 为剩余次数。$e=1$ 时称扩张未分歧，$f=1$ 时称之为完全分歧。

除有限维线性代数、有限阿贝尔群结构定理和有限伽罗瓦理论外，以下局部域基本定理作为引用结果使用。

**定理 38.2（局部域结构，引用）** 局部域的赋值唯一延拓到有限扩张，有限扩张仍然完备。上述记号下 $[L:\mathbb Q_p]=ef$，且在扩张塔中分歧指数和剩余次数分别相乘。$L$ 中存在唯一最大的未分歧子扩张，它在 $\mathbb Q_p$ 上的次数为 $f$，而 $L$ 在它之上完全分歧。在固定的代数闭包中，每个正整数 $d$ 对应唯一的 $d$ 次未分歧扩张。该扩张的伽罗瓦群是循环群，由剩余域弗罗贝尼乌斯的提升生成。

参见 [MIT 18.785 第 10 讲定理 10.1、10.20 及推论 10.5](https://math.mit.edu/classes/18.785/2015fa/LectureNotes10.pdf)。

**定理 38.3（惯性群，引用）** 若 $L/\mathbb Q_p$ 为有限伽罗瓦扩张，记 $G=\operatorname{Gal}(L/\mathbb Q_p)$。各自同构保持赋值并诱导剩余域自同构。有正合列

$$
1\longrightarrow I\longrightarrow G
\longrightarrow\operatorname{Gal}(k_L/\mathbb F_p)
\longrightarrow1.
$$

核 $I$ 称为惯性群，阶为 $e$，固定域为最大未分歧子扩张。限制到任一伽罗瓦中间扩张时，惯性群满射到相应的惯性群。

参见 [MIT 第 7 讲关于惯性群和分解群的正合列](https://math.mit.edu/classes/18.785/2015fa/LectureNotes7.pdf#page=6)。例如 $e=3,f=2$ 时，群 $G$ 有六个元素。剩余域的两个自同构各有三个提升，其中恒等自同构的三个提升构成惯性群。最大未分歧子域在基域上为二次，余下的三次扩张完全分歧。

**定理 38.4（完全分歧扩张与 Eisenstein 判别，引用）** 有限完全分歧扩张由任一上层素元生成。反过来，若局部域上的首一多项式除首项外的各系数都被基域素元整除，常数项不被该素元的平方整除，则此多项式不可约，添入一个根得到次数等于多项式次数的完全分歧扩张，且所添的根为上层素元。

参见 [MIT 2021 年第 11 讲引理 11.4 与定理 11.5](https://math.mit.edu/classes/18.785/2021fa/LectureNotes11.pdf#page=2)。以下固定 $\overline{\mathbb Q}_p$，所有局部扩张均在这个代数闭包内取合成及交。

## 38.3　单位根生成的两类局部扩张

**命题 38.5** 记 $R_d$ 为 $\mathbb Q_p$ 的 $d$ 次未分歧扩张，$T_0=\mathbb Q_p$，对 $s\ge1$ 置 $T_s=\mathbb Q_p(\zeta_{p^s})$。则

$$
R_d=\mathbb Q_p(\zeta_{p^d-1}).
$$

且 $T_s/\mathbb Q_p$ 完全分歧，次数为 $\varphi(p^s)$，并有

$$
\operatorname{Gal}(T_s/\mathbb Q_p)
 \simeq(\mathbb Z/p^s\mathbb Z)^\times .
$$

**证明。** $R_d$ 的剩余域有 $p^d$ 个元素，其非零元均为 $X^{p^d-1}-1$ 的单根。单根可以唯一提升到整数环中的根。具体地，若 $F(x)\equiv0\pmod{\pi^j}$ 且 $F'(x)$ 是单位，则

$$
F(x+c\pi^j)\equiv F(x)+c\pi^j F'(x)
\pmod{\pi^{j+1}}.
$$

由此唯一确定 $c\bmod\pi$，逐次迭代后由完备性得到真根。于是 $R_d$ 包含所有 $p^d-1$ 次单位根，其中当然有本原根。反过来，这些单位根的剩余类占满 $k_{R_d}^\times$，所以它们生成的子域的剩余次数至少为 $d$，只能是 $R_d$ 本身。这里约定 $\zeta_1=1$。

对 $T_s$ 考虑平移后的分圆多项式

$$
\Phi_{p^s}(1+X)=
 \sum_{j=0}^{p-1}(1+X)^{j p^{s-1}} .
$$

它的常数项为 $p$。模 $p$ 时令 $Y=X^{p^{s-1}}$，由 $(1+X)^{p^{s-1}}=1+Y$ 及多项式恒等式

$$
Y\sum_{j=0}^{p-1}(1+Y)^j=(1+Y)^p-1=Y^p
$$

知约化后只剩 $X^{p^{s-1}(p-1)}$。故它满足定理 38.4 的 Eisenstein 条件。$\zeta_{p^s}-1$ 是素元，扩张完全分歧且次数为 $\varphi(p^s)$。又 $T_s$ 含有所有本原 $p^s$ 次单位根，故伽罗瓦群作用于根的指数给出所述同构。$\square$

未分歧扩张与完全分歧扩张的交同时满足 $e=f=1$，因而等于基域。若二者均为伽罗瓦扩张，则合成域的伽罗瓦群为两个群的直积，次数等于次数之积。另一常用推论是，若 $(b,p)=1$，取 $d$ 使 $p^d\equiv1\pmod b$，则 $\mathbb Q_p(\zeta_b)\subseteq R_d$。

**引理 38.6** 记 $C_s$ 为阶为 $s$ 的循环群。若 $p$ 为奇素数，$r\ge1$，则 $T_{r+1}$ 含唯一的 $p^r$ 次子域 $V_r$，该子域在 $\mathbb Q_p$ 上为循环扩张。若 $p=2$，则 $\operatorname{Gal}(T_{r+2}/\mathbb Q_2)\simeq C_2\times C_{2^r}$。

**证明。** 奇素数情形，由二项式展开归纳得到

$$
v_p\bigl((1+p)^{p^j}-1\bigr)=j+1 .
$$

事实上，初始 $j=0$ 成立。若 $(1+p)^{p^j}=1+cp^{j+1}$，其中 $p\nmid c$，则再取 $p$ 次幂，一次项的赋值为 $j+2$，次数 $2$ 至 $p-1$ 的各项赋值至少为 $1+2(j+1)$，末项赋值至少为 $p(j+1)$。后两者均大于 $j+2$，故归纳成立。模 $p^{r+1}$ 时，$1+p$ 的阶恰为 $p^r$，它生成全部模 $p$ 余一的单位。有限阿贝尔群分解表明这是单位群的 $p$ 主分量，其余素数的主分量之积为唯一的阶 $p-1$ 的子群，取其固定域即得 $V_r$。

若 $p=2$，则

$$
v_2(5^{2^j}-1)=j+2 .
$$

因为 $5^{2^j}\equiv1\pmod4$，平方差分解中 $5^{2^j}+1$ 的赋值为一。于是模 $2^{r+2}$ 时，$5$ 的阶为 $2^r$，生成全部模四余一的单位。该子群与 $\langle-1\rangle$ 的交平凡，乘积覆盖全部单位，得第二个结论。$\square$

## 38.4　固定群指数的次数上界

若有限群 $G$ 的每个元素均满足 $g^N=1$，则称 $G$ 的指数整除 $N$。指数与群阶一般不同，例如 $C_2^3$ 有八个元素而指数为二。固定一个素数 $\ell$ 及 $r\ge1$，先考虑伽罗瓦群指数整除 $\ell^r$ 的有限阿贝尔扩张。其群为若干阶至多 $\ell^r$ 的循环 $\ell$ 群的直积。

**引理 38.7（合成域的次数比较）** 设这一类扩张的次数都不超过 $M$。若其中某个扩张 $B/\mathbb Q_p$ 满足 $[B:\mathbb Q_p]=M$，则该类中的每个 $A$ 均包含于 $B$。

**证明。** 限制同态

$$
\operatorname{Gal}(AB/\mathbb Q_p)
 \longrightarrow
\operatorname{Gal}(A/\mathbb Q_p)
 \times\operatorname{Gal}(B/\mathbb Q_p)
$$

是单射，因为同时固定 $A,B$ 就固定了它们的合成域。因此 $AB$ 的伽罗瓦群仍为指数整除 $\ell^r$ 的阿贝尔群。由 $B\subseteq AB$ 得 $M\le[AB:\mathbb Q_p]\le M$，故 $AB=B$。$\square$

令 $s=\min\{r,v_\ell(p-1)\}$。以下三节分别证明表中的上界。

| 条件 | 次数上界 | 达到上界的域 |
|---|---|---|
| $\ell\ne p$ | $\ell^{r+s}$ | $R_{\ell^r}$ 与 $T_1$ 中 $\ell^s$ 次子域的合成 |
| $\ell=p$ 且 $p$ 为奇数 | $p^{2r}$ | $R_{p^r}V_r$ |
| $\ell=p=2$ | $2^{2r+1}$ | $R_{2^r}T_{r+2}$ |

先验证第三列。有限域乘法群是循环群。由有限阿贝尔群结构定理，其指数可由某元素的阶实现。若指数小于群阶，则所有元素均为次数小于群阶的同一多项式 $X^a-1$ 的根，矛盾。所以 $T_1$ 的群 $\mathbb F_p^\times$ 是循环群，有唯一的指数为 $\ell^s$ 的子群，对应唯一的 $\ell^s$ 次子域。结合命题 38.5 与引理 38.6，表中三个域的伽罗瓦群依次为

$$
C_{\ell^r}\times C_{\ell^s},\qquad
C_{p^r}\times C_{p^r},\qquad
C_{2^r}\times C_2\times C_{2^r}.
$$

其指数和次数均符合要求。每个域还都包含在一个由单位根生成的局部扩张内。

## 38.5　群阶与剩余特征互素的情形

**命题 38.8** 若 $\ell\ne p$，且 $G=\operatorname{Gal}(L/\mathbb Q_p)$ 为指数整除 $\ell^r$ 的有限阿贝尔群，则 $[L:\mathbb Q_p]\le\ell^{r+s}$。

**证明。** 惯性商 $G/I$ 为循环群，其阶等于指数，故至多为 $\ell^r$。取 $L$ 的素元 $\pi$，在惯性群上定义

$$
\theta(\sigma)=\overline{\sigma(\pi)/\pi}
 \quad\text{于 }k_L^\times .
$$

因为 $\sigma$ 保持赋值，商为单位。若将素元换为 $u\pi$，多出的因子 $\sigma(u)/u$ 在剩余域中的值为一，故 $\theta$ 与素元无关。又因 $\sigma$ 对所有单位的剩余类作用平凡，由

$$
\frac{\sigma\tau(\pi)}{\pi}
=\sigma\left(\frac{\tau(\pi)}{\pi}\right)
\frac{\sigma(\pi)}{\pi}
$$

得到 $\theta(\sigma\tau)=\theta(\sigma)\theta(\tau)$。

设 $\theta(\sigma)=1$。若 $\sigma(\pi)=\pi$，则 $\sigma$ 既固定最大未分歧子域又固定素元。由定理 38.4，$\sigma=1$。否则令 $j=v_L(\sigma(\pi)-\pi)$，得

$$
\sigma(\pi)\equiv\pi+c\pi^j\pmod{\pi^{j+1}},
\qquad j\ge2,\quad v_L(c)=0.
$$

$\sigma$ 不改变 $c$ 的剩余类，且 $\sigma(\pi)^j\equiv\pi^j\pmod{\pi^{j+1}}$。因此逐次施行 $\sigma$ 后有

$$
\sigma^d(\pi)\equiv\pi+dc\pi^j\pmod{\pi^{j+1}}.
$$

取 $d$ 为 $\sigma$ 的阶，左端为 $\pi$，故 $dc\equiv0\pmod\pi$，推出 $p\mid d$。这与 $d$ 为 $\ell$ 的幂且 $\ell\ne p$ 矛盾。故 $\theta$ 单射。

选 $g\in G$ 使其诱导剩余域中的 $p$ 次幂。用素元 $g^{-1}(\pi)$ 计算 $\theta(\sigma)$ 再施行 $g$，得

$$
\theta(g\sigma g^{-1})=\theta(\sigma)^p .
$$

由于 $G$ 交换，左端就是 $\theta(\sigma)$，故像落在 $\mathbb F_p^\times$ 中。于是 $I$ 为循环群，其阶既整除 $p-1$ 又整除 $\ell^r$，至多为 $\ell^s$。乘以惯性商的阶即得结论。$\square$

例如 $p=7,\ell=2,r=3$ 时，未分歧部分的次数至多为八，惯性群的阶须同时整除六与八，至多为二。八次未分歧扩张与 $\mathbb Q_7(\zeta_7)$ 中的二次子域合成，恰得十六次扩张。

## 38.6　奇剩余特征下的初等阿贝尔扩张

当 $\ell=p$ 时，上节从 $p\mid d$ 导出的矛盾不再成立。若一个有限阿贝尔 $p$ 群有 $d$ 个非平凡循环直因子，则它有商 $C_p^d$。当其指数整除 $p^r$ 时，群阶至多为 $p^{rd}$。因此要得第二行上界，只需证明 $\mathbb Q_p$ 上群为 $C_p^d$ 的扩张必满足 $d\le2$。

**引理 38.9（根式的独立性）** 设域 $F$ 的特征不为 $p$ 且含有本原 $p$ 次单位根 $\zeta_p$。若 $M/F$ 的伽罗瓦群 $H$ 同构于 $C_p^d$，则存在 $y_1,\ldots,y_d\in M^\times$ 使 $a_i=y_i^p\in F^\times$，且各 $[a_i]$ 在

$$
V=F^\times/F^{\times p}.
$$

中线性无关。这里以类相乘作为向量加法，以取整数次幂作为 $\mathbb F_p$ 的标量作用。

**证明。** 取 $H$ 各直因子的生成元 $h_1,\ldots,h_d$。固定 $i$，令 $M_i$ 为其余生成元的共同固定域，则 $M_i/F$ 是由 $h_i$ 生成伽罗瓦群的循环 $p$ 次扩张。$h_i$ 作为 $M_i$ 上的 $F$ 线性映射，被 $X^p-1$ 消去。此多项式在 $F$ 中分解为互异一次因子，所以映射可对角化。因 $h_i$ 非恒等，它有特征值 $\zeta_p^j\ne1$。取对应非零特征向量，并将它取 $j$ 模 $p$ 的逆次幂，即得 $y_i$，满足

$$
h_i(y_i)=\zeta_py_i,\qquad h_j(y_i)=y_i\quad(j\ne i).
$$

各 $y_i^p$ 被整个 $H$ 固定，故在 $F^\times$ 中。若 $\prod_i a_i^{b_i}=z^p$，其中 $z\in F^\times$，则 $\prod_i y_i^{b_i}/z$ 为 $p$ 次单位根，因而也属于 $F$。对该式施行 $h_i$，得 $\zeta_p^{b_i}=1$，故每个 $b_i$ 都被 $p$ 整除。$\square$

设 $p$ 为奇素数，$E/\mathbb Q_p$ 的伽罗瓦群为 $C_p^d$。取

$$
F=\mathbb Q_p(\zeta_p),\qquad
M=EF,\qquad \Delta=\operatorname{Gal}(F/\mathbb Q_p).
$$

两域次数 $p-1,p^d$ 互素，因此 $E\cap F=\mathbb Q_p$，合成域的伽罗瓦群为直积。令 $H=\operatorname{Gal}(M/F)$，将 $\Delta$ 视为固定 $E$ 的自同构群。定义模 $p$ 分圆特征 $\chi:\Delta\to\mathbb F_p^\times$，

$$
\tau(\zeta_p)=\zeta_p^{\chi(\tau)} .
$$

它是同构。此处 $\chi$ 取遍全部非零剩余类，与前面取值 $\pm1$ 的二次特征有别。

**引理 38.10** 对 $M/F$ 使用引理 38.9 所得的 $d$ 个独立类均属于特征子空间

$$
W=\{[a]\in V:\ [\tau(a)]=[a]^{\chi(\tau)}
      \ \text{对所有 }\tau\in\Delta\}.
$$

**证明。** 对 $\tau\in\Delta$ 取整数 $c$ 代表 $\chi(\tau)$。因 $\tau$ 与 $h_i$ 交换，

$$
h_i(\tau y_i)=\tau(\zeta_p y_i)=\zeta_p^c\tau y_i .
$$

而 $h_i(y_i^c)=\zeta_p^c y_i^c$。其余生成元固定 $\tau y_i$ 及 $y_i^c$，故 $(\tau y_i)/y_i^c$ 属于 $F^\times$。取 $p$ 次幂表明 $\tau(a_i)/a_i^c\in F^{\times p}$，正是所要求的条件。$\square$

上述两引理给出了本章需要的 Kummer 理论论证。下面计算 $W$ 的维数上界。有关局部单位群的滤过，可参看 [Andrew Snowden 的讲义第 2 节](https://websites.umich.edu/asnowden/teaching/2019/776/cft-02.pdf#page=2)。

## 38.7　主单位群的滤过与分圆特征

令 $\pi=\zeta_p-1$，$\mathcal O=\mathcal O_F$，取 $v(\pi)=1$，则 $v(p)=p-1$ 且剩余域为 $\mathbb F_p$。定义主单位子群

$$
J_j=1+\pi^j\mathcal O\qquad(j\ge1).
$$

对于每个 $j\ge1$，映射 $1+b\pi^j\mapsto\bar b$ 给出 $J_j/J_{j+1}\simeq(\mathbb F_p,+)$。这是因为乘积中的交叉项被 $\pi^{2j}$ 整除，而 $2j\ge j+1$。

**引理 38.11** 对上述完全分歧扩张 $F=\mathbb Q_p(\zeta_p)$，有

$$
J_1^p=J_{p+1}.
$$

**证明。** 由 $\zeta_p^k=(1+\pi)^k\equiv1+k\pi\pmod{\pi^2}$，任一 $1+b\pi$ 乘以适当的 $\zeta_p^k$ 即可落入 $J_2$。这不会改变其 $p$ 次幂，故 $J_1^p=J_2^p$。

对 $j\ge2$，二项式展开给出

$$
(1+b\pi^j)^p
 \equiv1+pb\pi^j\pmod{\pi^{j+p}} .
$$

中间各项赋值至少为 $p-1+2j$，末项至少为 $pj$，二者均不小于 $j+p$。由于 $p/\pi^{p-1}$ 为单位，取 $p$ 次幂诱导同构

$$
J_j/J_{j+1}\longrightarrow J_{j+p-1}/J_{j+p},
\qquad \bar b\longmapsto \overline{p/\pi^{p-1}}\,\bar b.
$$

由 $j=2$ 得 $J_2^p\subseteq J_{p+1}$。反过来，给定 $z\in J_{p+1}$，先选 $b_2$ 使 $z/(1+b_2\pi^2)^p\in J_{p+2}$，再选 $b_3$ 使继续除以 $(1+b_3\pi^3)^p$ 后落入 $J_{p+3}$。依此递推，部分乘积 $\prod_{j=2}^N(1+b_j\pi^j)$ 在 $F$ 中收敛于 $J_2$ 中的元素 $y$，因为从第 $j$ 项起各修正均模 $\pi^j$ 余一。剩余商趋于一，所以 $y^p=z$。$\square$

例如 $p=3$ 时 $v(3)=2$，立方给出 $J_2/J_3$ 到 $J_4/J_5$ 的同构。但若直接取 $j=1$，一次项与末项可能具有相同赋值，不能略去后者。先利用 $\zeta_p$ 消去 $J_1/J_2$ 的分量正是为此。

**命题 38.12** 若 $p$ 为奇素数，则 $\dim_{\mathbb F_p}W\le2$。因而指数整除 $p^r$ 的有限阿贝尔扩张 $L/\mathbb Q_p$ 满足 $[L:\mathbb Q_p]\le p^{2r}$。

**证明。** 若 $[a]\in W$，则对 $\chi(\tau)=c$ 有 $(1-c)v(a)\equiv0\pmod p$，因为 $\tau$ 保持赋值且 $\tau(a)/a^c$ 是 $p$ 次幂。可选 $c\ne1$，故 $p\mid v(a)$。除以适当的 $\pi$ 的 $p$ 倍数次幂，可把 $a$ 取为单位。又剩余域中 $x^p=x$，故取与 $a$ 同剩余类的单位 $x$，再将 $a$ 除以 $x^p$，即得 $J_1$ 中的代表。

若两个 $J_1$ 中的代表之比为 $y^p$，则 $v(y)=0$ 且 $\bar y^p=1$，从而 $\bar y=1$。故 $y\in J_1$，由引理 38.11 可将 $W$ 识别为 $J_1/J_{p+1}$ 中的子空间。

对 $\tau\in\Delta$ 有

$$
\tau(\pi)=(1+\pi)^c-1\equiv c\pi\pmod{\pi^2},
$$

因 $\tau$ 固定剩余域，它在 $J_j/J_{j+1}$ 上作用为乘以 $c^j$，而取 $c$ 次幂在此商上的作用为乘以 $c$。设 $W$ 中一非零类属于 $J_j/J_{p+1}$ 但不属于 $J_{j+1}/J_{p+1}$。其在第 $j$ 个商中的像非零，因此

$$
c^{j-1}=1\qquad\text{对所有 }c\in\mathbb F_p^\times .
$$

因 $\mathbb F_p^\times$ 是 $p-1$ 阶循环群，在 $1\le j\le p$ 中只能有 $j=1$ 或 $j=p$。将 $W$ 映入 $J_1/J_2$，像至多一维，核中非零类的首个非零分量只能位于第 $p$ 层，故核包含于 $J_p/J_{p+1}$，也至多一维。于是 $\dim W\le2$。

若 $\operatorname{Gal}(L/\mathbb Q_p)$ 有 $d$ 个非平凡循环直因子，取其商 $C_p^d$ 对应的中间域 $E$。由引理 38.9 和 38.10 有 $d\le\dim W\le2$，故群阶至多为 $p^{2r}$。$\square$

## 38.8　二进平方类与循环四次扩张

当 $p=2$ 时，$\mathbb F_2^\times$ 只有一个元素，不能用上节的特征比较消去赋值分量。由引理 32.2，二进数的平方类由赋值奇偶与单位部分模八的剩余类唯一决定。两者分别有两种及四种可能，故

$$
\#(\mathbb Q_2^\times/\mathbb Q_2^{\times2})=8 .
$$

若阿贝尔二群有 $d$ 个非平凡循环直因子，则它有商 $C_2^d$。取此商对应的中间域，因 $-1\in\mathbb Q_2$，可直接应用引理 38.9，得到 $d\le3$。这一估计只给出次数上界 $2^{3r}$。要得到表中的 $2^{2r+1}$，还需限制其中一个循环因子的阶。

**引理 38.13** 二次扩张 $F=\mathbb Q_2(i)$，$i^2=-1$，不包含于任何循环四次扩张 $L/\mathbb Q_2$。

**证明。** 由 $-1\not\equiv1\pmod8$，$F$ 确为二次扩张。若有这样的 $L$，取其伽罗瓦群的生成元 $\sigma$。唯一二次子域 $F$ 为 $\sigma^2$ 的固定域，且 $\sigma(i)=-i$。选 $z$ 使 $\sigma^2(z)\ne z$，置

$$
y=z-\sigma^2(z),\qquad b=\frac{\sigma(y)}y .
$$

有 $y\ne0$ 且 $\sigma^2(y)=-y$，所以 $\sigma^2(b)=b$，从而 $b\in F$。但是

$$
b\,\sigma(b)=\frac{\sigma^2(y)}y=-1 .
$$

写 $b=x+it$，$x,t\in\mathbb Q_2$。上式给出 $x^2+t^2=-1$。将 $(x,t,1)$ 同时乘以二的适当整数次幂，得到至少有一项为单位的二进整数三元组，三个平方之和等于零。模四约化时平方只能余零或一，三项之和余零迫使所有坐标均为偶数，矛盾。$\square$

**命题 38.14** 设 $A/\mathbb Q_2$ 为有限阿贝尔扩张，伽罗瓦群指数整除 $2^r$，其中 $r\ge1$。则 $[A:\mathbb Q_2]\le2^{2r+1}$。

**证明。** 令 $A'=AF$，其中 $F=\mathbb Q_2(i)$。由引理 38.7 证明中的限制单射，$G'=\operatorname{Gal}(A'/\mathbb Q_2)$ 的指数仍整除 $2^r$。平方类计数给出至多三个非平凡循环直因子。限制到 $F$ 给出满射

$$
\psi:G'\longrightarrow C_2 .
$$

若所有非平凡直因子的阶均至少为四，则对每个循环因子的生成元 $g_j$，把 $\psi(g_j)$ 的代表 $0$ 或 $1$ 视为模四剩余类。因各因子的阶都被四整除，这一指定与生成元的阶关系相容，定义了同态

$$
\widetilde\psi:G'\longrightarrow C_4,
\qquad \widetilde\psi\bmod2=\psi .
$$

至少一个生成元映到 $1$，故同态为满射。又 $\ker\widetilde\psi\subseteq\ker\psi$，其固定域是包含 $F$ 的循环四次扩张，违反引理 38.13。

于是 $G'$ 至少有一个阶为二的循环直因子。其余至多两个因子的阶均不超过 $2^r$，因此

$$
[A:\mathbb Q_2]\le[A':\mathbb Q_2]
 \le2\cdot2^r\cdot2^r .
$$

$\square$

例如 $r=2$ 时，平方类维数的估计原本允许群阶为 $64$，而命题 38.14 给出上界 $32$。四次未分歧扩张与 $\mathbb Q_2(\zeta_{16})$ 合成，次数正好为 $4\cdot8=32$。

## 38.9　局部 Kronecker–Weber 定理

**定理 38.15** 对每个素数 $p$ 有

$$
A/\mathbb Q_p\ \text{有限阿贝尔}
\ \Longrightarrow\
A\subseteq\mathbb Q_p(\zeta_b)
\quad\text{对某个 } b\ge1.
$$

**证明。** 若群指数整除素数幂 $\ell^r$，由命题 38.8、38.12、38.14，表中三种次数上界分别成立。表中最后一列已给出了达到上界的域，故引理 38.7 表明 $A$ 包含于相应的域。由命题 38.5，这些域均包含于某个由单位根生成的域。

一般地，将有限阿贝尔群 $\operatorname{Gal}(A/\mathbb Q_p)$ 写成各素数主分量的直积。投影到各主分量的核所对应的中间域都有素数幂指数，且这些核的交平凡，故中间域的合成即为 $A$。取各分圆模数的最小公倍数为 $b$，便得结论。$\square$

若写 $b=p^ab'$，$p\nmid b'$，则由命题 38.5 可把结论改写为 $A\subseteq R_dT_a$，其中 $d$ 可取为使 $b'\mid p^d-1$ 的任意正整数。局部与全局两部分证明可与 [MIT 第 19 讲第 19.1 至 19.4 节](https://math.mit.edu/classes/18.785/2015fa/LectureNotes19.pdf)和 [Snowden 的证明](https://websites.umich.edu/asnowden/teaching/2019/776/cft-02.pdf)比较。本章采用固定群指数下的次数比较，并以二进平方和的障碍排除了循环四次提升。

## 38.10　全局惯性群与判别式

由局部结果返回有理数域，需要以下三个代数数论事实。

**定理 38.16（完备化与分解群，引用）** 若数域 $K$ 的素理想 $\mathfrak p$ 位于有理素数 $p$ 上方，则相应的完备化 $K_{\mathfrak p}/\mathbb Q_p$ 为有限扩张。若 $K/\mathbb Q$ 为伽罗瓦扩张，局部伽罗瓦群可认作全局群中保持 $\mathfrak p$ 的分解群，惯性群在完备化前后相同。位于同一 $p$ 上方的素理想彼此共轭，相应的惯性群也彼此共轭。

参见 [MIT 第 11 讲定理 11.4](https://math.mit.edu/classes/18.785/2015fa/LectureNotes11.pdf#page=3)及前引第 7 讲。选定相容的局部嵌入后，数域合成的完备化等于相应完备化的合成。事实上，后者是包含两个数域的有限完备扩张，因而包含前者。反过来，前者含有两个数域各自的闭包，所以也含有后者。

**定理 38.17（判别式与分歧，引用）** 取数域 $K$ 的整基 $\omega_1,\ldots,\omega_d$。判别式

$$
D_K=\det\bigl(\operatorname{Tr}_{K/\mathbb Q}(\omega_i\omega_j)\bigr)_{i,j}
$$

是非零整数，分歧的有理素数恰为其素因子。特别地，只有有限多个有理素数分歧。

参见 [MIT 2016 年第 12 讲定理 12.19](https://math.mit.edu/classes/18.785/2016fa/LectureNotes12.pdf#page=6)。

**定理 38.18（Minkowski 判别式界的推论，引用）** 若 $[K:\mathbb Q]>1$，则 $|D_K|>1$。因此有理数域没有在全部有限素数处均未分歧的非平凡有限扩张。

第二个断言结合定理 38.17 即得，且无需附加实处条件。参见 [MIT 第 13 讲推论 13.22、13.23](https://math.mit.edu/classes/18.785/2015fa/LectureNotes13.pdf#page=9)。

**引理 38.19** 若 $L/\mathbb Q$ 为有限阿贝尔扩张，$G=\operatorname{Gal}(L/\mathbb Q)$，则各有限素数处的惯性群 $I_p$ 生成 $G$。特别地，

$$
|G|\le\prod_p |I_p|.
$$

**证明。** 同一素数上方的惯性群彼此共轭，因 $G$ 交换，它们相同。令 $J$ 为所有 $I_p$ 生成的子群，则在 $L^J/\mathbb Q$ 中，每个有限处的惯性群均为平凡群，因为惯性群在限制下满射。由定理 38.18，$L^J=\mathbb Q$，所以 $J=G$。各惯性群可交换，故有限多个非平凡惯性群的直积通过相乘满射到 $G$，即得不等式。$\square$

## 38.11　全局分圆嵌入

**定理 38.1 的证明。** 设 $S$ 为在 $K$ 中分歧的有理素数集。定理 38.17 保证它有限。若 $S$ 为空，由定理 38.18 已知 $K=\mathbb Q$。以下对每个 $p\in S$ 选一个上方素理想 $\mathfrak p$。由定理 38.16，局部群是阿贝尔群的子群，故可用定理 38.15 得

$$
K_{\mathfrak p}\subseteq
 R_{d_p}\,\mathbb Q_p(\zeta_{p^{a_p}}).
$$

这里 $R_{d_p}$ 取在对应的 $\mathbb Q_p$ 上。由于 $p$ 已分歧，必有 $a_p>0$。令

$$
m=\prod_{p\in S}p^{a_p}.
$$

这个模数只采用局部扩张的 $p$ 幂次单位根部分，尚不能由局部包含关系直接推出全局包含。为作次数比较，令

$$
L=K\,\mathbb Q(\zeta_m).
$$

该扩张仍为有限阿贝尔扩张。若 $p\notin S$，则 $K$ 在该处未分歧，且 $p\nmid m$，所以 $E_m$ 也未分歧。两个未分歧局部扩张的合成仍未分歧，因为二者都包含于次数为其次数公倍数的未分歧扩张。

对于 $p\in S$，在 $L$ 中选延长 $\mathfrak p$ 的地方。$m$ 的与 $p$ 互素部分所给出的单位根全包含于某个有限未分歧扩张。将它与 $R_{d_p}$ 一并包含于较大的 $R_D$，由完备化和合成的相容性知 $L$ 的相应完备化包含于

$$
R_D\,\mathbb Q_p(\zeta_{p^{a_p}}).
$$

这个域的分歧指数恰为 $\varphi(p^{a_p})$。一方面它包含完全分歧扩张 $T_{a_p}$，故分歧指数至少为 $\varphi(p^{a_p})$。另一方面，总次数为 $D\varphi(p^{a_p})$，剩余次数至少为 $D$，故分歧指数至多为 $\varphi(p^{a_p})$。于是中间域的分歧指数满足 $|I_p(L)|\le\varphi(p^{a_p})$。

因 $E_m\subseteq L$，结合引理 38.19 及欧拉函数的乘法性得到

$$
\begin{aligned}
\varphi(m)&\le [L:\mathbb Q]\\
 &\le\prod_{p\in S}|I_p(L)|\\
 &\le\prod_{p\in S}\varphi(p^{a_p})=\varphi(m).
\end{aligned}
$$

首尾相等，故 $L$ 与其子域 $E_m$ 次数相同。因此

$$
L=\mathbb Q(\zeta_m),\qquad
\boxed{K\subseteq\mathbb Q(\zeta_m)} .
$$

$\square$

## 38.12　分圆模数与证明的适用范围

在 $\mathbb Q(\sqrt5)$ 中，非平凡自同构交换两个平方根。把它提升到 $E_5$ 时可用 $\zeta_5\mapsto\zeta_5^2$ 实现，提升后的自同构阶为四。因而本章按群指数构造容纳给定扩张的分圆域，容纳域本身的群指数可能更大。证明给出的 $m$ 也未必最小。结合第 37 章关于分圆域交的命题与同余条件的推论，才可确定最小模数与导子的关系。

全局步骤依赖 $\mathbb Q$ 没有非平凡的处处有限未分歧扩张。局部步骤则用到了特定的 $\mathbb Q_p$ 单位群结构与 $\mathbb Q_2$ 上 $x^2+y^2=-1$ 不可解的事实。故此证明的结论限于有理数域，未建立一般数域上的阿贝尔扩张分类。第 32 章的二进局部障碍在此直接排除了某类循环扩张，无须预先使用希尔伯特乘积公式。全章也没有使用一般阿廷互反律或张量谱估计作为存在性前提。

## 38.13　习题

**习题 38.1** 设 $p$ 为奇素数，求 $\mathbb Q_p$ 的全部初等阿贝尔 $p$ 扩张的合成域的次数、分歧指数与剩余次数，并求循环 $p$ 次子扩张的个数。这里初等阿贝尔指群指数整除 $p$。

**习题 38.2** 证明 $\mathbb Q_2$ 的全部二次扩张的合成域为 $\mathbb Q_2(\sqrt{-1},\sqrt2,\sqrt5)$，并确定其中唯一的未分歧二次子扩张。说明这三个平方类中哪一个由引理 38.13 排除了循环四次提升。

## 38.14　习题解答

**解答 38.1** 在次数表的第二行取 $r=1$。由引理 38.7 和命题 38.12，所有这样的扩张都包含于 $R_pV_1$。它本身的伽罗瓦群是 $C_p\times C_p$，所以合成域正是 $R_pV_1$，次数 $p^2$。两个因子分别未分歧和完全分歧，故 $e\ge p,f\ge p$，再用 $ef=p^2$ 得 $e=f=p$。循环 $p$ 次子扩张对应于 $\mathbb F_p^2$ 中的一维子空间，个数为 $(p^2-1)/(p-1)=p+1$，其中只有 $R_p$ 未分歧。

**解答 38.2** 奇单位模八的四个剩余类由 $-1,5$ 生成，分别为 $1,7,5,3$。再由 $2$ 控制赋值奇偶，得到 $\mathbb Q_2^\times/\mathbb Q_2^{\times2}$ 的一组基 $[-1],[2],[5]$。特征零的二次扩张均可由配方写为添一个平方根，故全部二次扩张的合成域正是所给的域。令 $\alpha=(1+\sqrt5)/2$，它满足 $X^2-X-1=0$。模二后得到不可约多项式 $X^2+X+1$，故 $\alpha$ 的剩余域次数至少为二。扩张本身次数为二，因而 $\mathbb Q_2(\sqrt5)$ 是未分歧二次扩张，由定理 38.2 它唯一。引理 38.13 排除了包含 $\mathbb Q_2(\sqrt{-1})$ 的循环四次扩张。
