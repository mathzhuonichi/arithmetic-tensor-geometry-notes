# 射影直线的射线类群与幂映射的阿廷互反律

## 四次覆盖的纤维

在 $\mathbb F_5$ 上考虑映射

$$
u^4=t
$$

若只取 $\mathbb F_5$ 中的解，$t=0$ 的原像为零，$t=1$ 有四个原像，而 $t=2,3,4$ 均无原像。为区分后三个纤维，需要研究几何点上的弗罗贝尼乌斯作用。

例如在代数闭包中取 $\gamma^4=2$。因 $\mathbb F_5^\times$ 的每个元素都是四次单位根，全部四个根为

$$
\gamma,\quad 2\gamma,\quad 3\gamma,\quad 4\gamma
$$

由 $\gamma^5=2\gamma$ 以及 $c^5=c$ 对所有 $c\in\mathbb F_5$ 成立，五次幂在这个纤维上作用为乘以 $2$。其轨道是

$$
\gamma\longmapsto2\gamma\longmapsto4\gamma
 \longmapsto3\gamma\longmapsto\gamma .
$$

在 $t=3$ 上方，乘数为 $3$，与乘以 $2$ 互逆。两者都形成一个四循环。在 $t=4$ 上方，乘数为 $-1$，四个根分成两个二循环。在 $t=1$ 上方，四个根均为不动点。由此，根的存在性、轨道长度与具体乘数给出逐步精细的三种信息。

本章考虑任意奇素数 $p$，令 $k=\mathbb F_p$，$K=k(t)$，$n=p-1$。我们将对 $t=u^n$ 的每个未分歧闭点计算算术弗罗贝尼乌斯，并确定除子到伽罗瓦群的映射。第 34 章坐标函数的取值公式将给出该映射的核。

## 模与射线类群

**定义 35.1** 在 $\mathbb P^1_k$ 上取有效除子

$$
\mathfrak m=[0]+[\infty].
$$

称为本章的模。一般地，若 $\mathfrak n=\sum_x m_x[x]$ 有效，则 $h\equiv1\pmod{\mathfrak n}$ 表示在每个 $m_x>0$ 的点有 $v_x(h-1)\ge m_x$。对上述 $\mathfrak m$，这个条件简化为 $h$ 在 $0,\infty$ 均正则，且 $h(0)=h(\infty)=1$。

令 $\mathcal D_{\mathfrak m}$ 为支集避开 $0,\infty$ 的除子群，即以有限闭点 $P\ne t$ 为基的自由阿贝尔群。令 $\mathcal D_{\mathfrak m}^0$ 为其零次子群，定义

$$
\mathcal R_{\mathfrak m}
 =\{\operatorname{div}h:\ h(0)=h(\infty)=1\}.
$$

满足同余条件的函数在两点均为单位，且乘积与逆仍满足该条件。由主除子次数为零可知 $\mathcal R_{\mathfrak m}$ 是 $\mathcal D_{\mathfrak m}^0$ 的子群。定义射线类群与零次射线类群

$$
\begin{aligned}
\operatorname{Cl}_{\mathfrak m}
 &=\mathcal D_{\mathfrak m}/\mathcal R_{\mathfrak m},\\
\operatorname{Cl}_{\mathfrak m}^0
 &=\mathcal D_{\mathfrak m}^0/\mathcal R_{\mathfrak m}.
\end{aligned}
$$

这些定义可参照 [Hess 与 Massierer 第 2 节，特别是式 (1) 到 (3)](https://arxiv.org/pdf/1304.2131#page=4)。

由定理 33.9，射影直线上每个零次除子都是主除子，且给出同一主除子的函数相差一个非零常数因子。若除子支集避开 $0,\infty$，可以用这个常数把无穷远处的值调整为一。原点的值能否同时成为一，取决于两个非零值的比。这个比值恰好由坐标函数在除子上的取值确定。

## 零次射线类群与次数分量

对 $D=\sum_P n_P[P]\in\mathcal D_{\mathfrak m}$，令

$$
\lambda(D)=t(D)=\prod_P
 \bigl((-1)^{\deg P}P(0)\bigr)^{n_P}\in k^\times .
$$

各 $P$ 均异于 $t$，故乘积中的每一因子均非零。由第 33 章的范数公式，$\lambda([P])$ 是 $t\bmod P$ 从 $k(P)$ 到 $k$ 的范数。显然 $\lambda(D+E)=\lambda(D)\lambda(E)$。

**定理 35.2** 映射 $\lambda$ 在零次射线类群上诱导同构

$$
\boxed{\operatorname{Cl}_{\mathfrak m}^0
  \ \xrightarrow{\ \lambda\ }\ k^\times}.
$$

在全射线类群上，以下映射也是同构。

$$
\begin{aligned}
\operatorname{Cl}_{\mathfrak m}
 &\longrightarrow \mathbb Z\oplus k^\times,\\
[D]&\longmapsto(\deg D,\lambda(D))
\end{aligned}
$$

**证明。** 若 $\deg D=0$，由定理 33.9 写 $D=\operatorname{div}h$。由于 $D$ 支集避开模的支集，$h$ 在两点均为单位。由推论 34.11，

$$
\lambda(D)=\frac{h(0)}{h(\infty)}.
$$

这个比值不随 $h$ 乘以常数而改变。若 $D\in\mathcal R_{\mathfrak m}$，显然 $\lambda(D)=1$。反过来，若 $\lambda(D)=1$，取 $h'=h/h(\infty)$，则 $h'$ 的主除子仍为 $D$，且 $h'(0)=h'(\infty)=1$。所以 $\lambda$ 在零次除子群上的核正是 $\mathcal R_{\mathfrak m}$。对任意 $a\in k^\times$，有 $\lambda([a]-[1])=a$，故为满射。

对任意次数的除子，利用一次点 $[1]$ 作分解

$$
D=\bigl(D-(\deg D)[1]\bigr)+(\deg D)[1].
$$

第一项次数为零，$\lambda$ 值与 $D$ 相同。故 $(\deg,\lambda)$ 的核仍为 $\mathcal R_{\mathfrak m}$。任给 $(d,a)\in\mathbb Z\oplus k^\times$，除子 $[a]-[1]+d[1]$ 映到这一元素，第二个同构得证。$\square$

若忽略次数分量，则 $\lambda(D)=1$ 不能推出 $D\in\mathcal R_{\mathfrak m}$。例如 $D=[1]$ 的 $\lambda$ 值为一，却有次数一，故不是主除子。取商 $\operatorname{Cl}_{\mathfrak m}/\langle[1]\rangle$ 才能消去无限循环分量。稍后将看到，这一取商正对应于指定点 $1$ 完全分裂。

**例 35.3** 在 $\mathbb F_5$ 上取 $P=t^2+2$。则 $\lambda([P]-2[1])=2$，故 $[P]-2[1]$ 与 $[2]-[1]$ 同属一个射线类。二者之差为下列函数的主除子。

$$
h=\frac{t^2+2}{(t-1)(t-2)}
$$

其分子与分母在 $0$ 处同取值 $2$，在无穷远处次数相同且首项系数均为一，故满足模条件。类似地，对任意 $a,b\in k^\times$ 有

$$
[a]+[b]-[ab]-[1]\in\mathcal R_{\mathfrak m}.
$$

相应的函数是 $(t-a)(t-b)/((t-ab)(t-1))$。这一关系直接说明零次射线类群中 $[a]-[1]$ 的加法对应于 $k^\times$ 中的乘法。

## 幂映射给出的伽罗瓦扩张

令 $L=k(u)$，把 $K=k(t)$ 通过 $t\mapsto u^n$ 嵌入 $L$。幂次不同的单项式经代入后仍有不同幂次，因此非零多项式不会变成零。对应的射影直线间的态射为

$$
[u_0:u_1]\longmapsto[u_0^n:u_1^n].
$$

把两个齐次坐标同时乘以 $c\ne0$ 时，像的两个坐标同时乘以 $c^n$，故映射与代表无关。有限坐标下即为 $t=u^n$。

**命题 35.4** 扩张 $L/K$ 为次数 $n$ 的阿贝尔扩张，常数域为 $k$。对 $c\in k^\times$ 定义

$$
\sigma_c(h(u))=h(cu).
$$

则

$$
\operatorname{Gal}(L/K)
 =\{\sigma_c:c\in k^\times\}\simeq k^\times .
$$

**证明。** 先证明下列元素构成 $L$ 的一组 $K$ 基。

$$
1,u,u^2,\ldots,u^{n-1}.
$$

若有 $K$ 线性关系，清去分母后可写成 $\sum_{j=0}^{n-1}A_j(u^n)u^j=0$，其中 $A_j\in k[t]$。第 $j$ 项中所有幂次均模 $n$ 余 $j$，不同项之间不能相消，因此每个 $A_j$ 为零。

由于 $u^n=t$，这些元素的 $K$ 线性张成空间在乘法下封闭。乘以其中任一非零元素均是单射，因为该空间包含在域 $L$ 中。有限维性使此单射为满射，故元素的逆也属于该空间。它是包含 $k$ 和 $u$ 的子域，必等于 $k(u)$。

固定 $K$ 的自同构由 $u$ 的像确定，而这个像必须是 $X^n-t$ 的根。所有 $cu$ 都是根，且彼此不同。代入 $u\mapsto cu$ 给出自同构，逆为 $\sigma_{c^{-1}}$，且 $\sigma_c\sigma_b=\sigma_{cb}$。故 $L$ 是可分多项式 $X^n-t$ 的分裂域，伽罗瓦群如所述。也可直接核对固定域。若 $\sum_{j=0}^{n-1}a_j u^j$ 对所有 $\sigma_c$ 不变，则 $a_j\ne0$ 蕴含 $c^j=1$ 对一切 $c\in k^\times$ 成立。在 $0<j<n$ 时这与 $X^j-1$ 的根数界矛盾，所以不动元属于 $K$。

最后，若 $z\in L^\times$ 在 $k$ 上代数，则 $k(z)$ 是有限域，故 $z^m=1$ 对某正整数 $m$ 成立。这要求所有闭点处 $v_x(z)=0$。对 $k(u)$ 使用命题 33.2 知 $z\in k^\times$，所以常数域未扩张。$\square$

## 分歧与完全分裂

设 $Q$ 是 $u$ 直线上的闭点，像为 $t$ 直线上的闭点 $P$。若 $\pi_P$ 为 $P$ 的局部参数，则称 $e(Q/P)=v_Q(\pi_P)$ 为分歧指数。任意单位在 $Q$ 处仍为单位，故对 $h\in K^\times$ 有 $v_Q(h)=e(Q/P)v_P(h)$。称 $f(Q/P)=[k(Q):k(P)]$ 为剩余次数。

**命题 35.5** 点 $0,\infty$ 在 $L/K$ 中完全分歧，其余点均未分歧。点 $1$ 完全分裂。

**证明。** 在 $t=0$ 上方只有 $u=0$，局部参数满足 $t=u^n$，故分歧指数为 $n$。无穷远处由 $1/t=(1/u)^n$ 得到相同结论。两处剩余域均为 $k$。

若 $P\ne t$ 为首一不可约多项式，则其上方的有限闭点对应 $P(u^n)$ 的首一不可约因子 $Q(u)$。事实上，映射 $k[t]\to k[u]/(Q)$，$t\mapsto u^n\bmod Q$ 的核包含 $(P)$，由极大性即等于 $(P)$，故给出剩余域嵌入 $k(P)\hookrightarrow k(Q)$。反过来，位于 $P$ 上方时必有 $Q\mid P(u^n)$，且因子重数就是 $v_Q(P(u^n))$。

依定理 33.5，$P$ 的根互异，且因 $P\ne t$ 而全都非零。对每个根 $\alpha$，取 $\gamma^n=\alpha$，则 $X^n-\alpha$ 的根为互异的 $c\gamma$，$c\in k^\times$。不同 $\alpha$ 所得根集不交，故 $P(u^n)$ 没有重根。这就证明了其余点未分歧。取 $P=t-1$ 时，全部 $n$ 个根均为 $k^\times$ 的元素，因而有 $n$ 个不同的一次点，均有分歧指数及剩余次数一。$\square$

## 闭点上的算术弗罗贝尼乌斯

设 $P\ne t$ 的次数为 $d$，在代数闭包中选择 $P$ 的根 $\alpha$ 与满足 $\gamma^n=\alpha$ 的根 $\gamma$。一次 $p$ 次幂将 $\gamma$ 送到 $\alpha^p$ 的纤维。要返回原来的几何纤维，所需的最小正迭代次数为 $d$。对应的映射为

$$
\gamma\longmapsto\gamma^{p^d}.
$$

这是相对于 $k(P)$ 的算术弗罗贝尼乌斯。其逆称为几何弗罗贝尼乌斯。下文统一采用算术约定。

**命题 35.6** 对每个未分歧闭点 $P$，令 $c_P=(-1)^dP(0)$。则 $L/K$ 中的算术弗罗贝尼乌斯为

$$
\operatorname{Frob}_P=\sigma_{c_P}.
$$

在每个 $Q\mid P$ 的剩余域上，它均诱导 $z\mapsto z^{p^d}$。

**证明。** 因 $n=p-1$，有

$$
\begin{aligned}
\frac{\gamma^{p^d}}{\gamma}
 &=\left(\gamma^{p-1}\right)^{1+p+\cdots+p^{d-1}}\\
 &=\alpha^{1+p+\cdots+p^{d-1}}\\
 &=N_P(t\bmod P)=(-1)^d P(0).
\end{aligned}
$$

最后一步是第 33 章的根范数公式。此值在 $k^\times$ 中。若将 $\gamma$ 换成 $b\gamma$，因 $b^{p^d}=b$，比值不变。若将 $\alpha$ 换成另一共轭根，范数中的因子仅发生循环置换，故结果仍为 $c_P$。

设 $\gamma$ 为 $Q$ 的一个根，则 $c_P\gamma=\gamma^{p^d}$ 仍为 $Q$ 的根。因此 $\sigma_{c_P}$ 保持 $Q$ 对应的地方。若 $h(u)$ 在 $Q$ 处正则，约分后分母在 $\gamma$ 及其共轭处均非零。由于系数属于 $k$，有

$$
(\sigma_{c_P}h)(\gamma)
   =h(c_P\gamma)
   =h(\gamma)^{p^d}.
$$

这验证了剩余域上的作用。若另有 $\sigma_c$ 诱导同一作用，把 $h$ 取为 $u$，得 $c\gamma=\gamma^{p^d}$。由 $\gamma\ne0$ 得 $c=c_P$，唯一性成立。$\square$

**推论 35.7（分解型）** 令 $r=\operatorname{ord}_{k^\times}(c_P)$。则 $P(u^n)$ 分解为 $n/r$ 个互异首一不可约因子，每个次数为 $dr$。在每个 $Q\mid P$ 处有 $f(Q/P)=r$。

**证明。** 若 $\gamma^{p^j}=\gamma$，则 $\alpha^{p^j}=\alpha$，故 $d\mid j$。每迭代 $d$ 次，$\gamma$ 乘以 $c_P$，而 $c_P$ 被弗罗贝尼乌斯固定，所以首次返回所需的迭代次数为 $dr$。由定理 33.5，每个不可约因子次数为 $dr$。共有 $dn$ 个互异根，故因子数为 $n/r$。最后利用剩余域塔的次数公式 $[k(Q):k]=[k(Q):k(P)]d$ 即得结论。$\square$

**例 35.8** 当 $p=5$ 时，一次点 $P=t-a$ 的 $c_P$ 等于 $a$。加上第 33 章的二次点可得下表。

| 闭点 $P$ | $c_P$ | $r$ | $P$ 上方各闭点的次数 |
|---|---|---|---|
| $t-1$ | $1$ | $1$ | $1,1,1,1$ |
| $t-2$ | $2$ | $4$ | $4$ |
| $t-3$ | $3$ | $4$ | $4$ |
| $t-4$ | $4$ | $2$ | $2,2$ |
| $t^2+2$ | $2$ | $4$ | $8$ |

第四行可由分解式直接检查。

$$
u^4-4=(u^2-2)(u^2+2).
$$

因 $2,-2$ 在 $\mathbb F_5$ 中均为非平方，两个二次因子皆不可约。末行则给出 $u^8+2$ 在 $\mathbb F_5$ 上不可约。仅检验它没有一次根不足以推出这一结论。具体地，令 $\gamma^4=\theta$，$\theta^2=3$，则

$$
\gamma^{25}=\gamma(\gamma^4)^6
=\gamma\theta^6=2\gamma .
$$

经过 $2,4,6,8$ 次五次幂后，$\gamma$ 分别乘以 $2,4,3,1$。奇数次迭代时 $\theta$ 尚未返回原值，因此 $\gamma$ 的轨道长度恰为八。

## 阿廷映射及其核

**定义 35.9** 由于 $\operatorname{Gal}(L/K)$ 交换，可将未分歧闭点的算术弗罗贝尼乌斯乘法延拓到避开模的除子群，定义阿廷映射

$$
\begin{aligned}
\operatorname{Art}_{L/K}:\mathcal D_{\mathfrak m}
 &\longrightarrow\operatorname{Gal}(L/K),\\
D=\sum_P n_P[P]&\longmapsto
  \prod_P\operatorname{Frob}_P^{n_P}.
\end{aligned}
$$

负重数对应自同构的逆幂。

**定理 35.10（显式阿廷互反律）** 对 $D\in\mathcal D_{\mathfrak m}$，有

$$
\boxed{\operatorname{Art}_{L/K}(D)=\sigma_{\lambda(D)}}.
$$

此映射限制在零次除子上诱导同构

$$
\boxed{\operatorname{Cl}_{\mathfrak m}^0
 \ \xrightarrow{\ \operatorname{Art}_{L/K}\ }
 \operatorname{Gal}(L/K)}.
$$

其在全部 $\mathcal D_{\mathfrak m}$ 上的核为

$$
\ker\operatorname{Art}_{L/K}
  =\mathcal R_{\mathfrak m}+\mathbb Z[1] .
$$

**证明。** 命题 35.6 给出 $\operatorname{Frob}_P=\sigma_{\lambda([P])}$。由于 $\sigma_c\sigma_b=\sigma_{cb}$，逐项相乘即得第一个公式。对 $h\equiv1\pmod{\mathfrak m}$，推论 34.11 给出

$$
\operatorname{Art}_{L/K}(\operatorname{div}h)
 =\sigma_{h(0)/h(\infty)}=\sigma_1 .
$$

于是映射通过射线类群分解。每个 $\sigma_a$ 都是 $[a]$ 的像，且 $[1]$ 的像为恒等映射，故 $[a]-[1]$ 已足以给出所有自同构。若一个零次除子映到恒等，则 $\lambda(D)=1$，由定理 35.2 得 $D\in\mathcal R_{\mathfrak m}$。这就证明了零次情形的同构。

一般地，若 $D$ 位于核内，则 $D-(\deg D)[1]$ 是核内的零次除子，属于 $\mathcal R_{\mathfrak m}$。反向包含由 $[1]$ 和 $\mathcal R_{\mathfrak m}$ 的像均平凡得到。$\square$

群的抽象同构类型并不确定这个映射。例如 $p=5$ 时，映射 $2\mapsto\sigma_2$ 与 $2\mapsto\sigma_3$ 都可延拓为 $\mathbb F_5^\times$ 到伽罗瓦群的同构。命题 35.6 的剩余域计算确定了算术弗罗贝尼乌斯对应的是前一个。

## 除子范数与互反核

记 $\mathcal D'$ 为 $u$ 直线上支集避开 $0,\infty$ 的除子群。对 $Q\mid P$，定义除子范数

$$
\operatorname{Nm}_{L/K}[Q]=[k(Q):k(P)]\,[P],
$$

再按加法延拓。它保持除子次数，因为 $\deg Q=[k(Q):k(P)]\deg P$。

**推论 35.11** 阿廷映射的核还可表示为

$$
\ker\operatorname{Art}_{L/K}
 =\mathcal R_{\mathfrak m}
  +\operatorname{Nm}_{L/K}\mathcal D'.
$$

**证明。** 由推论 35.7，$r=[k(Q):k(P)]$ 是 $c_P$ 的乘法阶。因此 $\operatorname{Art}_{L/K}(r[P])=\sigma_{c_P}^r=1$，即范数的像包含在核内。另一方面，$[1]$ 是 $u=1$ 这一点的范数。结合定理 35.10 的核公式即得两边相等。$\square$

在例 35.8 中，八次点的范数是 $4[t^2+2]$，对应 $\sigma_2^4=1$。此处系数为剩余次数 $4$。若将绝对次数 $8$ 写为系数，所得除子次数会变成 $16$，与范数保持次数矛盾。

## 指定完全分裂点的射线类域

此前已经直接证明 $L/K$ 为阿贝尔扩张，常数域未变，且仅在 $0,\infty$ 处完全分歧，$1$ 完全分裂。定理 35.10 证明了模 $\mathfrak m$ 的射线主除子都在阿廷映射的核内。依照 [Hess 与 Massierer 定义 2.5](https://arxiv.org/pdf/1304.2131#page=5)，这说明 $\mathfrak m$ 为该扩张的一个模。因为任一模的支集都必须包含分歧点，两处分歧点的系数又已各为一，$\mathfrak m$ 是最小的模。

为了证明 $L$ 的最大性，必须比较其他阿贝尔扩张。关于指定分裂条件的射线类域，参看 [Roland Auer 的命题 1.3](https://arxiv.org/pdf/math/9803065#page=5)。

**定理 35.12（引用的函数域类域论结果）** 设 $E/K$ 是具有模 $\mathfrak m$ 的有限阿贝尔函数域扩张。则其阿廷映射由 $\operatorname{Cl}_{\mathfrak m}$ 满射到 $\operatorname{Gal}(E/K)$。两个具有该模的有限阿贝尔扩张的合成域仍以 $\mathfrak m$ 为模，且其弗罗贝尼乌斯限制到各子域为相应的弗罗贝尼乌斯。

上述结果引用 [Hess 与 Massierer 定理 2.6、推论 2.7 及定理 3.3](https://arxiv.org/pdf/1304.2131#page=5)。以下最大性证明使用这些一般结果，本章此前的扩张次数、分歧、剩余域作用及核的计算均已独立完成。

**推论 35.13** 在固定的代数闭包中，$L$ 是所有以 $\mathfrak m$ 为模并使点 $1$ 完全分裂的有限阿贝尔扩张中最大的一个。

**证明。** 设 $E/K$ 为任一满足条件的扩张。合成域 $EL/K$ 仍为有限阿贝尔扩张，且具有同一个模。点 $1$ 的弗罗贝尼乌斯限制到 $E$ 与 $L$ 均为恒等，因而在 $EL$ 上也是恒等。定理 35.12 的满射可进一步通过 $[1]$ 所生成子群的商分解。于是由定理 35.2，

$$
[EL:K]\le
\#\bigl(\operatorname{Cl}_{\mathfrak m}/
  \langle[1]\rangle\bigr)=p-1 .
$$

但 $L\subseteq EL$ 且 $[L:K]=p-1$，故 $EL=L$，即 $E\subseteq L$。$\square$

指定完全分裂点的条件不能任意省去。仅限制分歧时，可以取任意有限常数域扩张 $\mathbb F_{p^s}(t)/\mathbb F_p(t)$。闭点 $P$ 的算术弗罗贝尼乌斯在常数上为 $z\mapsto z^{p^{\deg P}}$，其作用由次数模 $s$ 决定。例如常数由 $\mathbb F_5$ 扩大至 $\mathbb F_{25}$ 时，一次点的作用交换 $\theta,-\theta$，二次点的作用是二十五次幂，已经为恒等。全射线类群的整数分量正是这些常数扩张所需的次数信息。

## 二次子扩张

令

$$
w=u^{(p-1)/2},\qquad w^2=t .
$$

若 $t$ 在 $K$ 中有平方根，则 $v_0(t)=1$ 必为偶数，矛盾。因此 $k(w)/K$ 的次数为二。自同构 $\sigma_c$ 在此子域上的限制满足

$$
\sigma_c(w)=c^{(p-1)/2}w=\chi_p(c)w .
$$

由推论 34.12 证明中的范数恒等式，对每个未分歧闭点 $P$ 有

$$
\chi_p(c_P)=\chi_{k(P)}(t\bmod P).
$$

若该符号为正，$t\bmod P$ 在 $k(P)$ 中有两个平方根，$P$ 在二次子扩张中完全分裂。若为负，则 $X^2-(t\bmod P)$ 在 $k(P)$ 上不可约，两个根在二次剩余域扩张中互为共轭，算术弗罗贝尼乌斯交换它们。

例如 $p=5$ 时 $w=u^2$，因而 $u$ 与 $-u$ 有相同的像。$\sigma_2,\sigma_3$ 在原扩张中互逆，限制到二次子域都把 $w$ 送到 $-w$。$\sigma_4$ 在原扩张中交换每对相反根，限制到二次子域则为恒等。这个子扩张恰好解释了取二次特征后所保留的部分。

## 乘法置换的阶与渐近谱代价

为研究第 31 章的构造，必须明确自同构诱导的置换。$\sigma_c$ 固定 $k$ 中每个常数，而将函数 $h(u)$ 变为 $h(cu)$。以 $\operatorname{ev}_a$ 表示在 $u=a$ 处取值，则在有定义时

$$
\operatorname{ev}_a\circ\sigma_c=\operatorname{ev}_{ca}.
$$

以下采用这个复合约定，在 $t=1$ 上方的根集 $k^\times$ 上取置换 $a\mapsto ca$，记其二元置换矩阵为 $P_c$。若 $D$ 给出的阿廷自同构为 $\sigma_c$，定义

$$
f_c=I-P_c
$$

并据此构造三点张量 $B(f_c)$。这里的指标集有 $n=p-1$ 个元素。若如第 34 章那样另加固定点零，则定义域维数和核维数都增加一，差映射的秩不变，谱代价增加一。

**命题 35.14** 设 $r$ 是 $c$ 在 $k^\times$ 中的阶。在 [A01 定理 1.1](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3) 的假设下，对单位正三角形上的张量 $B(f_c)$ 有

$$
\begin{aligned}
\operatorname{rank}_{\mathbb F_2} f_c&=n-\frac nr,\\
\mathscr C(B(f_c))&=n+\frac12\left(n-\frac nr\right).
\end{aligned}
$$

**证明。** 因 $a\ne0$，$c^ja=a$ 当且仅当 $c^j=1$。故每个循环长度都为 $r$，共有 $n/r$ 个循环。核由在各循环上恒定的向量构成，维数为 $n/r$。由秩与零化度公式得第一式，再用推论 31.9 得第二式。$\square$

取 $p=5$ 得

| $c$ | 循环数 | $\mathscr C(B(f_c))$ | 二次子域上的作用 |
|---|---|---|---|
| $1$ | $4$ | $4$ | 恒等 |
| $2$ | $1$ | $11/2$ | 对换 |
| $3$ | $1$ | $11/2$ | 对换 |
| $4$ | $2$ | $5$ | 恒等 |

已知 $n$ 时，单个谱代价确定 $r$，因而由推论 35.7 可确定给定次数的闭点的分解型。若只保留谱代价是否为整数，则恰好确定二次子域上的作用。事实上，补入固定点零不改变置换符号，由引理 31.3 与定理 31.10 有

$$
(-1)^{2\mathscr C(B(f_c))}
=(-1)^{\operatorname{rank}f_c}
=\chi_p(c).
$$

单个谱代价一般不足以确定阿廷自同构。取

$$
D_2=[2]-[1],\qquad D_3=[3]-[1].
$$

二者给出的谱代价均为 $11/2$，但 $D_2+D_3\in\mathcal R_{\mathfrak m}$，而 $2D_2\notin\mathcal R_{\mathfrak m}$。事实上，前者是下列函数的主除子。

$$
\frac{(t-2)(t-3)}{(t-1)^2},
$$

此函数在零点取 $6=1$，在无穷远处取一。后者的首一代表 $(t-2)^2/(t-1)^2$ 在零点取 $4$，在无穷远处取一，两值的比不能用常数倍改变。于是第 34 章的两组乘数 $(2,3)$ 与 $(2,2)$ 确实可以由具体的射线类给出。

这里还有复合与直和的区别。两个二元映射独立取直和时，两组的总谱代价均为 $11$。但除子相加对应阿廷自同构在同一根集上的复合。两次复合结果分别为恒等与乘以 $4$，相应的谱代价分别为 $4$ 与 $5$。

## 带有指定比较置换的谱值族

若在同一有序根集上可以与指定的置换比较，则可构造一族数值以确定完整的乘数。对每个 $b\in k^\times$ 定义

$$
C_b(c)=\mathscr C\bigl(B(P_c-P_b)\bigr).
$$

这里 $P_c-P_b$ 是二元矩阵之差，$b$ 保留为数值族的索引。

**命题 35.15** 在命题 35.14 的假设下，有

$$
C_b(c)=n+\frac12
 \left(n-\frac{n}{\operatorname{ord}(c/b)}\right).
$$

其唯一最小值为 $n$，恰在 $b=c$ 时达到。若 $b\ne c$，则 $C_b(c)\ge n+n/4$。

**证明。** 左乘 $P_b^{-1}$ 不改变秩，而 $P_b^{-1}(P_c-P_b)=P_{c/b}-I$。应用命题 35.14 得到公式。$b=c$ 时差为零，否则 $c/b$ 的阶至少为二，代入即得下界。$\square$

在 $p=5$ 时，对各行固定 $c$，各列固定 $b$，得

$$
\begin{array}{c|rrrr}
 c\backslash b&1&2&3&4\\ \hline
1&4&11/2&11/2&5\\
2&11/2&4&5&11/2\\
3&11/2&5&4&11/2\\
4&5&11/2&11/2&4
\end{array}
$$

第二行与第三行在第一列相同，在第二列已有区别。若忘掉列指标，每一行都给出同一个多重集，因为 $b\mapsto c/b$ 是 $k^\times$ 的双射。这个恢复结果的前提是已给定可作用在同一根集上的置换，并且能够与各个指定参考置换构造差映射。一个无索引的谱值或一个闭点的次数都不足以产生这一族数据。

从几何上看，对每个非零几何点 $\alpha$，集合 $\{\gamma:\gamma^n=\alpha\}$ 上有 $k^\times$ 的自由且传递的作用。任取两个根 $\gamma,\gamma'$，唯一把前者送到后者的元素为 $\gamma'/\gamma$，因为其 $n$ 次幂为一。选择一个根可将整个纤维与群识别，改变这一选择只会同时改变所有根的标记。例如在 $t=2$ 的纤维上，从 $\gamma$ 改用 $3\gamma$ 作基准，算术弗罗贝尼乌斯仍为乘以 $2$。这说明命题 35.6 的乘数独立于基准根。对带有额外结构的对象及其遗忘映射，同样需要分别确定纤维中的选择、对这些选择的群作用，以及几何点沿弗罗贝尼乌斯轨道返回时诱导的置换。

## 习题

**习题 35.1** 在 $k=\mathbb F_5$ 上取 $P=t^2+t+1$。验证其不可约，求 $[P]-2[1]$ 的射线类以及 $P(u^4)$ 的全部不可约因子的次数。写出一个满足模条件且主除子为 $[P]-2[1]$ 的函数。

**习题 35.2** 令 $s\mid n$，$w=u^{n/s}$。求 $K(w)/K$ 的次数与阿廷映射的核，并用 $c_P$ 的阶表示一个未分歧点 $P$ 在此子扩张中的剩余次数。核的描述应同时适用于任意次数的除子。

## 习题解答

**解答 35.1** 判别式为 $1-4=-3=2$ 于 $\mathbb F_5$，为非平方，故 $P$ 不可约。$c_P=(-1)^2P(0)=1$，故 $\lambda([P]-2[1])=1$。该零次除子属于 $\mathcal R_{\mathfrak m}$，可取 $h=(t^2+t+1)/(t-1)^2$，两端取值均为一。由推论 35.7，$P(u^4)$ 有四个互异不可约二次因子。

**解答 35.2** 因 $w^s=t$，按命题 35.4 的幂次模 $s$ 分类证明，$1,w,\ldots,w^{s-1}$ 构成 $K$ 基，故次数为 $s$。限制到此子域时 $\sigma_c(w)=c^{n/s}w$，所以阿廷映射的核为

$$
\{D\in\mathcal D_{\mathfrak m}:\lambda(D)^{n/s}=1\}.
$$

在定理 35.2 的同构下，此核模 $\mathcal R_{\mathfrak m}$ 为 $\mathbb Z\oplus\{c\in k^\times:c^{n/s}=1\}$，整数分量没有限制。若 $c_P$ 的阶为 $r$，则 $c_P^{n/s}$ 的阶为 $r/\gcd(r,n/s)$。在几何纤维上每次施行相对弗罗贝尼乌斯即乘以这个元素，故剩余次数正是 $r/\gcd(r,n/s)$。
