# 有理数域的射线类群与分圆子域的范数群

## 素数的乘积与有理数的剩余类

在五次分圆域中，考察三个自同构

$$
\operatorname{Frob}_2\operatorname{Frob}_3,\qquad
\operatorname{Frob}_{11},\qquad
\operatorname{Frob}_3^2\operatorname{Frob}_{19}^{-1}.
$$

由定理 36.7，它们在 $\zeta_5$ 上的作用分别由以下三个指数决定。

$$
2\cdot3\equiv 11\equiv 3^2/19\equiv1\pmod5 .
$$

其中 $19$ 在模 $5$ 的单位群中取逆。因而三个自同构均为恒等。左侧的定义涉及多个不同素数处的剩余域，右侧的计算则只需要正有理数模 $5$ 的剩余类。这种等式把未分歧素数处的弗罗贝尼乌斯与模数所指定的同余条件联系起来。

本章固定 $m\ge2$，仍记 $E_m=\mathbb Q(\zeta_m)$ 和 $U_m=(\mathbb Z/m\mathbb Z)^\times$。我们先计算 $E_m/\mathbb Q$ 的阿廷映射，再将其限制到任意中间域。由此可分别用同余条件和理想范数描述映射的核。

## 分式理想与正生成元

对 $p\nmid m$ 的各素数取整数 $n_p$，其中只有有限多个非零。记

$$
D=\sum_{p\nmid m} n_p[p],\qquad
r(D)=\prod_{p\nmid m}p^{n_p}.
$$

前者是由这些素数生成的自由阿贝尔群中的元素，后者是与 $m$ 互素的正有理数。这里互素表示最简分数的分子分母均与 $m$ 互素。由有理整数唯一分解，$D\mapsto r(D)$ 是从加法群到乘法群的同构。

$\mathbb Z$ 的非零分式理想是 $\mathbb Q$ 的非零 $\mathbb Z$ 子模 $\mathfrak a$，满足 $d\mathfrak a\subseteq\mathbb Z$ 对某个正整数 $d$ 成立。因 $d\mathfrak a$ 为非零整理想，它等于某个 $c\mathbb Z$，$c>0$。所以 $\mathfrak a=(c/d)\mathbb Z$。两个生成元之比为 $\mathbb Z^\times=\{\pm1\}$ 中的元素，故正生成元唯一。对上式的 $D$ 可取

$$
\mathfrak a(D)=r(D)\mathbb Z .
$$

理想乘积由所有两两乘积的整数线性组合构成，因而 $(r\mathbb Z)(s\mathbb Z)=rs\mathbb Z$。记所有与 $m$ 互素的非零分式理想组成的群为 $I(m)$。于是 $D$ 相加、正有理数相乘和分式理想相乘给出同一个群的三种表示。

在一般数域中，并非每个理想都有一个生成元。例如在 $R=\mathbb Z[\sqrt{-5}]$ 中，理想 $\mathfrak p=(2,1+\sqrt{-5})$ 的商环同构于 $\mathbb F_2$。事实上，将 $\sqrt{-5}$ 送到 $1$ 定义了满射 $R\to\mathbb F_2$，其核由条件 $a+b\equiv0\pmod2$ 刻画。因

$$
a+b\sqrt{-5}=(a-b)+b(1+\sqrt{-5}),
$$

该核正是 $\mathfrak p$。若 $\mathfrak p$ 由 $a+b\sqrt{-5}$ 生成，则它在 $R$ 中的指数必为乘法矩阵行列式的绝对值

$$
\left|\det\begin{pmatrix}a&-5b\\ b&a\end{pmatrix}\right|
=a^2+5b^2 .
$$

但 $a^2+5b^2=2$ 无整数解，矛盾。此例说明推广到数域时须保留理想群，取其模主理想群的商便得到通常的理想类群。

## 实处的正性条件与射线类群

**定义 37.1** 对 $\mathfrak a=r\mathbb Z\in I(m)$，取唯一正生成元 $r=a/b$，其中 $a,b$ 均与 $m$ 互素。定义 $\rho_m(\mathfrak a)=ab^{-1}\bmod m$，记

$$
P_{m,+}=\{r\mathbb Z\in I(m):r>0,\ r\equiv1\pmod m\}.
$$

称 $I(m)/P_{m,+}$ 为 $\mathbb Q$ 上模 $m\infty$ 的射线类群。

若 $p^e\parallel m$，有限处的同余条件即 $v_p(r-1)\ge e$。因 $b$ 在该处为单位，此条件等价于 $a\equiv b\pmod{p^e}$。中国剩余定理将各处条件合成模 $m$ 的同余。模中的 $\infty$ 则要求实现同余的生成元在实处为正。

**命题 37.2** 剩余类映射 $\rho_m$ 诱导同构

$$
I(m)/P_{m,+}\simeq U_m .
$$

若省去实处条件，所得射线类群同构于 $U_m/\{1,-1\}$。

**证明。** 若改变正生成元的分数表示，交叉相乘后在 $U_m$ 中约去分母可知剩余类不变。映射 $\rho_m$ 保持乘法，每个可逆剩余类都可取正整数代表，故它是满射。其核依定义为 $P_{m,+}$。若允许任意符号的生成元，则 $r\mathbb Z$ 有一个生成元模 $m$ 余一，当且仅当正生成元模 $m$ 余 $\pm1$，故商群如所述。$\square$

在 $m=5$ 时，理想 $4\mathbb Z$ 也由 $-4$ 生成，且 $-4\equiv1\pmod5$。若省去实处条件，它即代表单位类。然而 $\sigma_4$ 在 $E_5$ 上是复共轭，$\zeta_5\mapsto\zeta_5^{-1}$，作用非平凡。相应的商群只能描述复共轭不动的部分。

一般地，令 $s_m=\zeta_m+\zeta_m^{-1}$。这是实数，且 $\zeta_m$ 满足

$$
X^2-(\zeta_m+\zeta_m^{-1})X+1=0 .
$$

当 $m>2$ 时，$\zeta_m$ 非实，故 $[E_m:\mathbb Q(s_m)]=2$。复共轭固定 $s_m$ 并交换这两个不同的根，所以 $\mathbb Q(s_m)$ 正是 $E_m$ 的最大实子域，其伽罗瓦群为 $U_m/\{1,-1\}$。若 $m=2$，则两根相同，$E_2=\mathbb Q$，商群亦平凡。

## 分圆域的显式互反等式

**定义 37.3** 对 $\mathfrak a(D)\in I(m)$ 定义阿廷映射

$$
\Psi_m(\mathfrak a(D))=
\prod_{p\nmid m}\operatorname{Frob}_p(E_m/\mathbb Q)^{n_p}.
$$

由定理 36.7，各因子均定义在未分歧素数处，并以算术弗罗贝尼乌斯为约定。伽罗瓦群交换，故此式与乘积顺序无关，且给出群同态。

**定理 37.4** 对任意 $\mathfrak a(D)\in I(m)$ 有

$$
\Psi_m(\mathfrak a(D))(\zeta_m)=\zeta_m^{\,r(D)\bmod m}.
$$

因此

$$
\ker\Psi_m=P_{m,+},\qquad
I(m)/P_{m,+}\xrightarrow{\ \sim\ }
\operatorname{Gal}(E_m/\mathbb Q).
$$

**证明。** 由定理 36.7，每个 $\operatorname{Frob}_p$ 是 $\sigma_{p\bmod m}$。在单位群中按整数次幂相乘，负指数表示取逆，故

$$
\Psi_m(\mathfrak a(D))
=\sigma_{\prod_{p\nmid m}p^{n_p}\bmod m}
=\sigma_{\rho_m(\mathfrak a(D))}.
$$

结合推论 36.5 与命题 37.2 即得核及所述同构。$\square$

此处的满射性只用到每个单位类有一个正整数代表。分解该整数为素数之积，即可把指定的自同构写成若干弗罗贝尼乌斯之积。若要求由单个素数实现给定的剩余类，则需另一个存在性结论。

## 二次子域中的互反律

**例 37.5** 在 $E_8$ 中，$\sqrt2=\zeta_8+\zeta_8^{-1}$。将指数乘以 $a\in U_8$ 后，当 $a\equiv1,7\pmod8$ 时这个和不变，当 $a\equiv3,5\pmod8$ 时变为相反数。对任意奇素数 $p$，取 $p$ 上方剩余域并用横线表示约化，则

$$
\overline{\sigma_p(\sqrt2)}
=\overline{\sqrt2}^{\,p}
=2^{(p-1)/2}\overline{\sqrt2}.
$$

由于 $p\ne2$，$\overline{\sqrt2}$ 非零，可约去它。比较两边的符号并用欧拉判别法，得到

$$
\left(\frac2p\right)
=\begin{cases}
1,&p\equiv1,7\pmod8,\\
-1,&p\equiv3,5\pmod8 .
\end{cases}
$$

这是第二补充律在八次分圆域中的证明。

**例 37.6** 在 $E_5$ 中令 $v=\zeta_5+\zeta_5^{-1}$。由第 36 章的计算知 $(2v+1)^2=5$。指数乘以 $2$ 或 $3$ 时，$v$ 变为 $-1-v$，故 $2v+1$ 变号。指数乘以 $1$ 或 $4$ 时，$v$ 不变。若 $p\ne2,5$，则 $2v+1$ 在 $p$ 上方的剩余域中非零，且两符号可区分。将上例中的 $\sqrt2$ 换为 $2v+1$ 得

$$
\left(\frac5p\right)=
\begin{cases}
1,&p\equiv1,4\pmod5,\\
-1,&p\equiv2,3\pmod5 .
\end{cases}
$$

右端正是 $\left(\frac p5\right)$，因而得到二次互反律中一个素数为 $5$ 的情形。在整个 $E_5$ 上互逆的自同构 $\sigma_2,\sigma_3$，限制到 $\mathbb Q(\sqrt5)$ 均为非平凡自同构。

## 中间域及其同余子群

设 $H\le U_m$，通过推论 36.5 将其视为伽罗瓦群的子群，令

$$
F=E_m^H .
$$

由有限伽罗瓦理论基本定理，子群与中间域反向对应。因 $U_m$ 交换，每个子群均正规，故 $F/\mathbb Q$ 仍为伽罗瓦扩张，且 $\operatorname{Gal}(F/\mathbb Q)\simeq U_m/H$。

**命题 37.7** 设 $\Psi_F$ 是在 $I(m)$ 上由 $F/\mathbb Q$ 的算术弗罗贝尼乌斯定义的阿廷映射。则 $\Psi_F$ 是 $\Psi_m$ 限制到 $F$ 所得的满射，其核为

$$
C_H=\{r\mathbb Z\in I(m):r>0,\ r\bmod m\in H\}.
$$

每个包含 $P_{m,+}$ 的子群 $C\le I(m)$ 都是唯一一个分圆子域 $F\subseteq E_m$ 在上述意义下的阿廷核。

**证明。** 对 $p\nmid m$，在 $E_m$ 中选取一个上方素理想 $\mathfrak P$，令 $\mathfrak p=\mathfrak P\cap\mathcal O_F$。由于扩张塔中分歧指数相乘，$p$ 在 $F$ 中也未分歧。约化映射给出的嵌入 $\mathcal O_F/\mathfrak p\hookrightarrow\mathcal O_m/\mathfrak P$ 与 $p$ 次幂相容，故上层弗罗贝尼乌斯在 $F$ 上的限制正是下层的算术弗罗贝尼乌斯。对素数幂作乘法延拓即得

$$
\Psi_F(\mathfrak a)=\rho_m(\mathfrak a)H.
$$

于是满射性及核公式由命题 37.2 得到。若 $P_{m,+}\subseteq C$，令 $H=\rho_m(C)$，则 $C=\rho_m^{-1}(H)$。对应中间域就是 $E_m^H$，由伽罗瓦对应可知其唯一性。$\square$

## 理想范数与阿廷核

对 $F$ 的素理想 $\mathfrak p$，若 $\mathfrak p\cap\mathbb Z=p\mathbb Z$ 且 $\#(\mathcal O_F/\mathfrak p)=p^f$，则称 $f$ 为剩余次数，并定义理想范数

$$
N_{F/\mathbb Q}\mathfrak p=p^f\mathbb Z.
$$

利用非零分式理想的素理想分解，将范数乘法延拓到所有非零分式理想。记 $I_F(m)$ 为 $F$ 中支集避开 $m$ 上方素理想的分式理想群。

**引理 37.8** 若 $p\nmid m$，则 $p$ 在 $F=E_m^H$ 中的剩余次数为 $pH$ 在 $U_m/H$ 中的阶。因此

$$
P_{m,+}\,N_{F/\mathbb Q}I_F(m)\subseteq C_H .
$$

**证明。** 这里采用数域分解群的基本定理。对有限伽罗瓦扩张，保持给定上方素理想的自同构组成分解群，它到剩余域伽罗瓦群的作用映射为满射，核称为惯性群。未分歧时惯性群平凡，故算术弗罗贝尼乌斯的阶等于剩余域扩张次数。由命题 37.7，它在 $F$ 上对应于 $pH$，所以 $f$ 是使下式成立的最小正整数。

$$
p^f\bmod m\in H.
$$

于是每个素理想范数 $p^f\mathbb Z$ 都在 $C_H$ 中。再用乘法性和 $P_{m,+}\subseteq C_H$ 得到所求包含关系。$\square$

需要保留式中的射线主理想群。例如 $m=5,F=E_5$ 时，$6\mathbb Z$ 属于核，因为 $6\equiv1\pmod5$。然而 $2,3$ 的剩余次数都为四，任一理想范数在这两个素数处的指数都须被四整除。因此 $6\mathbb Z$ 不能单独写成理想范数。

**定理 37.9（分圆子域的范数群）** 设 $H\le U_m$，$F=E_m^H$。则

$$
\begin{aligned}
C_H&=P_{m,+}\,N_{F/\mathbb Q}I_F(m),\\
I(m)/C_H&\simeq U_m/H
\simeq\operatorname{Gal}(F/\mathbb Q).
\end{aligned}
$$

**证明。** 第一式只剩反向包含。引用狄利克雷算术级数素数定理，每个模 $m$ 的可逆剩余类都含无穷多个素数。对 $r\mathbb Z\in C_H$，取正生成元 $r$，选素数 $l\equiv r\pmod m$。由于 $l\bmod m\in H$，引理 37.8 表明 $l$ 在 $F$ 中的剩余次数为一。取其上方任一素理想 $\mathfrak L$，则 $N_{F/\mathbb Q}\mathfrak L=l\mathbb Z$，故

$$
r\mathbb Z=
\bigl((r/l)\mathbb Z\bigr)\,N_{F/\mathbb Q}\mathfrak L .
$$

右端第一因子有正生成元 $r/l\equiv1\pmod m$，所以属于 $P_{m,+}$。结合引理 37.8 即得第一式，第二式来自命题 37.7。$\square$

证明只需所指定同余类含有一个素数。在这里使用独立的狄利克雷定理，可避免用一般阿廷互反律的推论来证明正在建立的特殊情形。

**例 37.10** 取 $m=5$，$H=\{1,4\}$，则 $F=\mathbb Q(\sqrt5)$。因 $9\equiv4\pmod5$，有 $9\mathbb Z\in C_H$。可选 $l=19$，于是 $9/19\equiv1\pmod5$，而 $19$ 在 $F$ 中完全分裂。任取其上方一个素理想，范数即为 $19\mathbb Z$。另一方面，$3H$ 在 $U_5/H$ 中的阶为二，故 $3$ 上方素理想的范数已经是 $9\mathbb Z$。这表明射线主理想与范数的乘积分解并不唯一。

## 分圆域的交与导子

若 $m\mid M$，在同一个复数域中取 $\zeta_m=\zeta_M^{M/m}$。限制自同构即为剩余类的约化 $U_M\to U_m$。此映射为满射。在整除 $m$ 的素数处，将可逆类提升到所需的更高素数幂模数。在只整除 $M$ 的素数处指定类为一。由中国剩余定理可同时满足这些条件。

**命题 37.11** 约定 $E_1=\mathbb Q$。任意正整数 $a,b$ 都满足

$$
E_a\cap E_b=E_{\gcd(a,b)}.
$$

**证明。** 令 $M=\operatorname{lcm}(a,b)$。对 $d\mid M$ 记 $K_d=\ker(U_M\to U_d)$，其中 $U_1$ 取平凡群。在中国剩余定理给出的素数幂分解下，$K_d$ 在 $p^e\parallel M$ 的分量为模 $p^{v_p(d)}$ 余一的单位群。若 $v_p(d)=0$，整个分量不受限制。对每个 $p$，对应 $a,b$ 的两个局部核相互包含，其生成群等于指数较小者所确定的局部核。因此

$$
\langle K_a,K_b\rangle=K_{\gcd(a,b)}.
$$

在 $E_M$ 中同时被两个子群固定等价于被它们的生成群固定，取固定域即得结论。$\square$

若 $F$ 已包含在某个分圆域中，令 $f$ 为使 $F\subseteq E_f$ 的最小正整数。对任一 $F\subseteq E_m$，命题 37.11 给出 $F\subseteq E_{\gcd(f,m)}$，故 $f\mid m$。这个最小整数还可直接由同余条件刻画。

**推论 37.12** 设 $F\subseteq E_m$。若整数 $d\ge1$ 满足如下条件，即所有与 $md$ 互素且正生成元模 $d$ 余一的理想在 $F$ 上的阿廷作用均为恒等，则 $F\subseteq E_d$。反之若 $F\subseteq E_d$，上述条件成立。

**证明。** 在 $E_M$ 中工作，其中 $M=\operatorname{lcm}(m,d)$。对 $\ker(U_M\to U_d)$ 中任一元素，取与 $M$ 互素的正整数代表 $r$。其素因子都不整除 $M$，故定理 37.4 表明 $\sigma_r$ 限制到 $F$ 后就是 $r\mathbb Z$ 的阿廷作用。由假设它为恒等。因此 $F$ 包含于该核的固定域 $E_d$。逆向由定理 37.4 对 $E_d$ 的公式及限制相容性得到。$\square$

所以 $f$ 等于这个扩张导子的有限部分。实处是否出现，取决于复共轭在 $F$ 上是否非平凡。以 $\mathbb Q(\sqrt5)$ 为例，它包含于 $E_5$ 且不等于 $\mathbb Q$，故最小的 $f$ 为 $5$。虽然伽罗瓦群只有两个元素，有限模数并未减小。由于它为实子域，实处条件可以省去。

至此已知一个模的射线类群、该群各商对应的分圆子域以及这些子域的阿廷核。可参阅 [Sutherland 第 21 讲中的有理数例子](https://math.mit.edu/classes/18.785/2016fa/LectureNotes21.pdf)和[第 22 讲的范数群与存在定理](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf)。本章使用了有限伽罗瓦理论、理想分解、未分歧处的分解群定理和狄利克雷定理。尚需证明任一有限阿贝尔扩张都包含于某个分圆域。第 38 章将用局部分歧理论证明这一点。此前的三点张量公式并未提供这个存在性结论。

## 习题

**习题 37.1** 在 $E_8$ 中取 $F=\mathbb Q(\sqrt2)$。求固定 $F$ 的子群 $H\le U_8$，写出阿廷核 $C_H$，并判定 $15\mathbb Z$ 是否属于该核，是否属于 $N_{F/\mathbb Q}I_F(8)$。

**习题 37.2** 设 $F$ 是 $E_m$ 的子域，$f$ 为最小的分圆模数。证明 $f\not\equiv2\pmod4$。再求 $E_{12}\cap E_{18}$ 及 $E_{12}E_{18}$。

## 习题解答

**解答 37.1** 由例 37.5 有 $H=\{1,7\}$，故 $C_H$ 由正生成元模 $8$ 余 $1$ 或 $7$ 的理想构成。$15\equiv7\pmod8$，所以 $15\mathbb Z\in C_H$。但 $3,5$ 都不属于 $H$，在二次扩张 $F$ 中的剩余次数均为二。任一理想范数在两处的指数均为偶数，故 $15\mathbb Z$ 不属于上述范数群。

**解答 37.2** 若 $f=2s$ 且 $s$ 为奇数，则 $\zeta_{2s}=-\zeta_s^{(s+1)/2}$，所以 $E_{2s}=E_s$，与最小性矛盾。命题 37.11 给出 $E_{12}\cap E_{18}=E_6=E_3$。又 $\zeta_{12}=\zeta_{36}^3$，$\zeta_{18}=\zeta_{36}^2$，故 $\zeta_{12}/\zeta_{18}=\zeta_{36}$，从而 $E_{12}E_{18}=E_{36}$。
