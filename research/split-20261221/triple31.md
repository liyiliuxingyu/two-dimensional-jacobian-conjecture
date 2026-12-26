# 二重最高系数的三种可能

## G678a　首项可以是一个平方

沿用 G667a，$h_0=\gcd(N,\operatorname{supp}\phi)$，$d=\gcd(h_0,I)$，置 $h'=h_0/d$，$x=1/(t-\gamma)$。一般图上 $w=\phi+zY^I$。由 (677a)，$\mathcal L$ 的最高 $Y$ 次项的系数正比于
$$
                  (t-\gamma)^2(z^{h'}-f(t))^d,\qquad
                            f(t)=c(t)^{h'} .                  \tag{678}
$$
$f$ 非恒定且为 $t$ 有理函数，由常数项知它在 $t=\infty$ 有界，有限极点只能是 $\gamma$，其极阶 $e$ 满足 $ed\le2$。故 $f$ 是 $x$ 的恰好 $e$ 次多项式。只有三种表项
$$
                    (d,e)=(1,1),\ (1,2),\ (2,1).
$$
第一项给一个常根 $\gamma$ 和一个变化根。第二项给两个不同的变化根，允许二次式在 $\mathbb C(z)$ 上分裂。第三项给同一个变化根两次。不能在这里沿用 G667b 的单根排除。

## G678b　严格次数和整除性

由 G668 的平均及 G675a 的严格性论证，使用 (677b)，得
$$
             M A_*>\alpha B_t,\qquad
             A_*=qa,\qquad \deg_Y\mathcal L(t,Y^N,\psi)=B_t A_* .
                                                               \tag{678a}
$$
因为 (678) 在 $t=\gamma$ 要么降次，要么取非零常数。另设
$$
       \nu=a_\gamma/B_t-1,\qquad Q=\deg_y J_U=N-1+I .
$$
由 (665) 分别乘以 $M_i$ 再相加，及 $M<B_t$，
$$
             \nu M\ge b_1+b_2+2,\qquad
                  \nu B_t>b_1+b_2+2 .                        \tag{678b}
$$
由 $\lambda^{h_0}$ 和 $c\lambda^I$ 有理，得
$$
              h_0\nu\in\mathbb Z,\qquad
                  I h_0\nu\equiv ed\pmod{h_0}.               \tag{678c}
$$
确实 $c$ 在 $\gamma$ 处极阶 $e/h'$，$\lambda$ 在此零阶 $1+\nu$。当 $ed=1$ 时 $\nu$ 的既约分母为 $h_0$，当 $ed=2$ 时须保留公因子二。

特别地，$\epsilon_i$ 都为一时 $\alpha/M$ 是 $1/m_i$ 的加权平均，至少等于其中的较小值。它对应较小的 $b_i$，因为 $mp/(qm-1)$ 随 $m$ 严格下降。有零标记时较小的 $b_i$ 对应零标记。
