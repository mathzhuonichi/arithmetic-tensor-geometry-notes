# 圆周上的系数估计与非正交误差截断

设 $Y=Z+G+L$，令 $C=Y-L=Z+G$。第 26 章用 $\langle C,L\rangle=0$ 推得不同误差位置集合对应的边界张量在平均意义下正交。如果只把目标中的一个非零坐标减半，这个条件一般就不再满足。本章引入一个复变量，先将含有相同数目 $L$ 的项相加，再估计这些和的平方范数。所得阈值依赖于 $\langle C,L\rangle$，在正交情形恰好退化为上一章的结果。

## 张量值多项式的离散 Parseval 等式

考虑一个有两个可变位置的收缩，固定其余全部因子，以 $[U,V]$ 表示两位置分别取 $U,V$ 后的结果。将两处都替换为 $C+zL$，由双线性有

$$
\begin{aligned}
V(z)&=[C,C]+z\{[C,L]+[L,C]\}+z^2[L,L]\\
&=V_0+zV_1+z^2V_2 .
\end{aligned}
$$

若希望截去含一个 $L$ 的全部项，应估计 $\|V_1\|_F$。逐项估计会失去同次数项之间的抵消。例如标量乘积 $((1+z)/2)^2$ 的三项系数为 $1/4,1/2,1/4$，而 $((1+z)/2)((1-z)/2)$ 的一次项系数为零。两式展开后，四个乘积项的系数绝对值均为 $1/4$。

**引理 27.1（离散 Parseval 等式）** 设 $V(z)=\sum_{j=0}^n z^j V_j$，系数在同一有限维复内积空间中。令 $\zeta=\exp(2\pi\mathrm i/(n+1))$，则对任意实数 $x>0$，

$$
\frac1{n+1}\sum_{k=0}^n\|V(x\zeta^k)\|^2
=\sum_{j=0}^n x^{2j}\|V_j\|^2.
$$

**证明。** 展开每个范数平方，$\langle V_i,V_j\rangle$ 的系数为 $x^{i+j}\zeta^{k(j-i)}$。有限几何级数给出

$$
\frac1{n+1}\sum_{k=0}^n \zeta^{k(j-i)}
=
\begin{cases}
1,&i=j,\\
0,&0\le i,j\le n,\ i\ne j .
\end{cases}
$$

故平均后只剩对角项。$\square$

对 $n=2$ 取 $\omega=\exp(2\pi\mathrm i/3)$，便有

$$
\frac13\sum_{k=0}^2\|V(x\omega^k)\|_F^2
=\|V_0\|_F^2+x^2\|V_1\|_F^2+x^4\|V_2\|_F^2.
$$

半径 $x>1$ 加大了高次项的权重。若只在 $1,-1$ 两点求值，次数 $0$ 与 $2$ 的项无法区分，例如 $1-z^2$ 在两点均为零。选择 $n+1$ 个等分点的作用就在于避免次数模周期后重合。

## 由局部内积确定圆周上界

以下保留第 26 章对几何值 $w$、全空间谱上确界 $\mathcal P$ 及超额 $K_A$ 的约定。在两类误差并存时，取偶整数 $D\ge2$ 和整数 $b\ge0,q\ge1$，假设 $D^bZ$ 为整数张量且 $G_i\in D^q\mathbb Z$。令 $\beta=b/(q+b)$。仅有范数误差时令 $G=0,\beta=0$，并允许任意实或复系数。设

$$
\rho=\frac{\|C\|_F}{\|Y\|_F},\qquad
\varepsilon=\frac{\|L\|_F}{\|Y\|_F},\qquad
c=\frac{\langle C,L\rangle}{\|Y\|_F^2}.
$$

内积在左因子共轭线性。由 $Y=C+L$ 得

$$
1=\rho^2+2\operatorname{Re}c+\varepsilon^2.
$$

当张量为实数时，$c$ 已由两个范数确定。对任意 $|z|=x$ 有

$$
\begin{aligned}
\frac{\|C+zL\|_F^2}{\|Y\|_F^2}
&=\rho^2+2\operatorname{Re}(zc)+x^2\varepsilon^2\\
&\le \rho^2+2x|c|+x^2\varepsilon^2 = M(x)^2 .
\end{aligned}
$$

取 $M(x)$ 为非负平方根。若 $c\ne0$，选 $z=x\overline c/|c|$ 即可取等。由此可见，控制全圆上的最大范数必须考虑 $c$ 的相位。例如 $Y=1,L=-1/2$ 时，$C=3/2$，在 $z=1$ 处绝对值为 $1$，在 $z=-1$ 处则为 $2$。

**命题 27.2（圆周估计）** 在第 26 章双误差不等式的几何与算术假设下，定义

$$
\alpha_\circ=\inf_{x>1}\frac{\log M(x)}{\log x},
\qquad \theta_\circ=1-\alpha_\circ-\beta .
$$

若 $\theta_\circ>0$，则 $Z\ne0$ 且

$$
\begin{aligned}
\theta_\circ\bigl(w-\mathcal P(Z)\bigr)
\le{}&\alpha_\circ K_L+\beta K_G\\
&+\Delta(S)\mathsf h(\theta_\circ,\alpha_\circ,\beta).
\end{aligned}
$$

其中 $K_A=(\mathcal P(A)-w)_+$，$K_0=0$。本命题由第 24、25 章的证明推出，只改变范数误差对应的截断条件。

**证明。** $M$ 在 $[1,\infty)$ 上不减，且 $M(1)\ge1$，故 $\alpha_\circ\ge0$。若 $\varepsilon\ge1$，则 $M(x)\ge x$，从而 $\theta_\circ\le0$。因此假设保证 $\varepsilon<1$。若 $Z=0$，则在每个 $Y_i=1$ 处有 $|L_i|=|1-G_i|\ge1$，矛盾。

先与逐项估计比较。由 $|c|\le\rho\varepsilon$，

$$
\begin{aligned}
M(x)&\le\rho+x\varepsilon,\\
\alpha_\circ&\le\alpha_1
:=\inf_{x>1}\frac{\log(\rho+x\varepsilon)}{\log x}\\
&\le\log(1+3\varepsilon).
\end{aligned}
$$

最后一步取 $x=2$ 并用 $\rho\le1+\varepsilon$。由第 25 章关于熵比值的单调性，在原估计有效的区域，新的右端除以 $\theta_\circ$ 后不大于原来相应的上界。

### 固定随机变换并按次数分组

选 $\ell>\alpha_\circ,u>\beta$ 且 $\ell+u<1$。无整除误差时取 $u=0$。由下确界定义，可固定 $x>1$ 使 $x^{-\ell}M(x)<1$。此后按第 25 章的次序选定辅助边及比较所需的余量，再增大盒的边长 $R$。

在第 24 章的收缩中，每个端口独立施行带符号的随机置换，内部连接两端也独立。对所有 $z$ 采用同一组随机变换。将每个目标副本替换为 $C+zL$，其他辅助边与校验张量保持不变，得到边界张量值多项式

$$
V(z)=\sum_{j=0}^n z^jV_j.
$$

其中 $n=RN$，边界输入的对数维数为 $a_N=O(N)$。系数 $V_j$ 是恰含 $j$ 个 $L$ 的所有项的和。对固定的 $z$，第 24 章的二阶矩计算给出

$$
\mathbb E\|V(z)\|_F^2
=2^{a_N}
\left(\frac{\|C+zL\|_F^2}{\|Y\|_F^2}\right)^n.
$$

对复数系数，展开平方时在第一因子共轭即可。带符号置换仍是酉变换，消去非对角项与平均对角项的论证不变。对单点指标使用命题 26.5 证明中的单端口校验，以保持 $c$ 的原值。

先对固定的随机变换应用引理 27.1，再取随机期望。两次运算都是有限平均，交换次序得

$$
\begin{aligned}
\sum_{j=0}^n x^{2j}\mathbb E\|V_j\|_F^2
&=\frac1{n+1}\sum_{k=0}^n
  \mathbb E\|V(x\zeta^k)\|_F^2\\
&\le 2^{a_N}M(x)^{2n}.
\end{aligned}
$$

令 $E=\sum_{j>\ell n}V_j$，这里已经将 $z$ 取回 $1$。由 Cauchy–Schwarz 不等式，

$$
\begin{aligned}
\mathbb E\|E\|_F^2
&\le(n+1)\sum_{j>\ell n}\mathbb E\|V_j\|_F^2\\
&\le(n+1)2^{a_N}
\bigl[x^{-\ell}M(x)\bigr]^{2n}.
\end{aligned}
$$

取某次实现使平方范数不超过期望。记 $\kappa=-\log(x^{-\ell}M(x))>0$，则

$$
\log\|E\|_F\le -\kappa RN+\tfrac12a_N+\tfrac12\log(n+1).
$$

在原构造中 $\log(n+1)=O(\log N)$。因此对每个固定的 $c_0>0$，充分大的 $R$ 都给出 $\|E\|_F\le2^{-c_0N}$。圆周平均引入的多项式因子并未改变所需的精度率。

### 算术条件与第二次截断

复数 $x\zeta^k$ 只用于系数估计。最终所取的 $V_j$ 由 $C,L$、整数校验张量及带符号置换直接计算得到。因为 $D^b C,D^b L$ 均为整数张量，所以 $D^{bn}E$ 为整数张量。由 $\log(2+bn)=O(\log N)$ 可满足高精度比较中的分母条件。即使原问题在实数域上，最终近似也保持实系数。

把保留项中的 $C$ 展开为 $Z+G$。若 $G$ 出现 $i$ 次，则该项逐坐标属于 $D^{qi-b(n-i)}\mathbb Z$。当 $i>un$ 时，所获整除指数严格大于 $((q+b)u-b)n$，后者为正比例的 $n$。因此第二次截断与第 24 章完全相同。第 25 章中按局部次数组成直和、按所有位置平均并利用熵凹性的论证，适用于这里的 $\ell,u$。固定网格上的比较给出相应不等式。令 $\ell,u$ 从上方分别趋于 $\alpha_\circ,\beta$，即得命题。纯范数情形只需作第一次截断。$\square$

## 非负实内积下的显式公式

**推论 27.3** 若 $c$ 为非负实数，则

$$
\alpha_\circ=c+\varepsilon^2
=\frac{\langle Y,L\rangle}{\|Y\|_F^2}.
$$

**证明。** 此时 $\rho^2,2c,\varepsilon^2$ 是三个非负数，和为 $1$。对 $1,x,x^2$ 作加权算术与几何平均比较，得

$$
M(x)^2\ge x^{2c+2\varepsilon^2}.
$$

于是 $\alpha_\circ\ge c+\varepsilon^2$。另一方面，令 $x=1+s$，则

$$
M(1+s)^2=1+2(c+\varepsilon^2)s+\varepsilon^2s^2.
$$

令 $s\downarrow0$，即有 $\log M(1+s)/\log(1+s)\to c+\varepsilon^2$。由 $Y=C+L$ 得最后一个等号。$\square$

当 $c=0$ 时，恰好恢复命题 26.5 的阈值。若 $Y$ 有 $d$ 个非零坐标，只将其中一个坐标减去 $t$，$0\le t\le1$，则

$$
\varepsilon^2=t^2/d,\qquad c=t(1-t)/d,\qquad
\alpha_\circ=t/d .
$$

因此阈值随删去比例线性变化。若 $L=tY$，则 $\alpha_\circ=t$。此时 $G=0$ 且 $t<1$ 时，$Z=(1-t)Y$ 与 $Y$ 的谱值完全相同。圆周估计仍允许正的损失，原因在于按次数截断和估算位置熵时没有使用全部因子成比例这一附加信息。故此阈值并不构成所有可能估计的最优性结论。

## 三种范数阈值的比较

取两个距离为 $1$ 的端点，令

$$
Y=I_{16},\qquad L=\tfrac12E_{11},\qquad
G=16E_{12},\qquad Z=Y-L-G .
$$

取 $D=2,b=1,q=4$，则 $\beta=1/5$。两个误差矩阵均为秩一，$K_L=K_G=0$，而 $w=4$，$\Delta=1$。直接计算得

$$
\rho^2=61/64,\qquad
\varepsilon=1/8,\qquad c=1/64.
$$

原定理的阈值为 $\log(1+3/8)$。第 24 章逐项估计取半径 $4$ 时给出 $\log((\sqrt{61}+4)/8)/2$，这里没有对半径取下确界。圆周估计则由推论 27.3 得 $\alpha_\circ=1/32$。三种方法均以 $4-\mathsf h/\theta$ 为对数秩下界，表中小数作近似展示。

| 所用估计 | 范数阈值 | 剩余比例 | 对数秩下界 | 整数秩下界 |
|---|---|---|---|---|
| A01 定理 8.1 | $0.45943$ | $0.34057$ | $-0.43124$ | $1$ |
| 逐项估计取 $x=4$ | $0.28098$ | $0.51902$ | $1.16761$ | $3$ |
| 命题 27.2 | $0.03125$ | $0.76875$ | $2.81326$ | $8$ |

最后一行在向上取整前约为 $7.029$。实际的 $Z$ 为对角元均非零的上三角矩阵，故秩为 $16$。这些估计仅利用相对范数、局部内积、分母与谱值超额，适用于任意个端点。

## 习题

**习题 27.1** 对固定 $x>1$，利用带权的 Cauchy–Schwarz 不等式，将命题 27.2 的均方误差上界中的因子 $n+1$ 换成一个只依赖 $x$ 的常数。

**习题 27.2** 假定 $\rho\varepsilon>0$，$M(1)>1$ 且 $\varepsilon<1$。证明 $\alpha_\circ$ 在惟一的有限半径 $x>1$ 处达到，并写出求该半径的方程。

## 习题解答

**解答 27.1** 将各项写成 $V_j=x^{-j}(x^jV_j)$，则

$$
\left\|\sum_{j>\ell n}V_j\right\|_F^2
\le\frac{x^{-2\ell n}}{1-x^{-2}}\sum_{j=0}^n x^{2j}\|V_j\|_F^2.
$$

取期望再用离散 Parseval 等式，所得常数为 $(1-x^{-2})^{-1}$。

**解答 27.2** 以自然对数令 $t=\ln x$，$g(t)=\ln M(e^t)$。则 $2g(t)=\ln(\rho^2+2|c|e^t+\varepsilon^2 e^{2t})$。其二阶导数是取值于 $\{0,1,2\}$ 的分布的方差，权重正比于括号内三项。首尾两项均为正，故 $g''(t)>0$。函数 $tg'(t)-g(t)$ 在 $t>0$ 上严格递增，当 $t\downarrow0$ 时趋于 $-\ln M(1)<0$。当 $t\to\infty$ 时，$g(t)=t+\ln\varepsilon+O(e^{-t})$ 且 $g'(t)=1+O(e^{-t})$，故该函数趋于 $-\ln\varepsilon>0$。其唯一零点是 $g(t)/t$ 的最小点，对应方程为

$$
\frac{x|c|+x^2\varepsilon^2}{M(x)^2}\ln x=\ln M(x).
$$
