# 直接取第一目标的前两阶根

## G3150a　展开的两个系数

沿用 G3138 的单前缀，先取 $W=3$，不限制 $r$。有 $K=1$，$B=3R=m+n$，$e=2R-1$。置 $u=1/g$，$v=xu^R=1/H$，取 (3140) 的 $N$，其 $n$ 个非零根均为单根。固定一般目标值 $u_*$，在 $\mathbb C(u)[[v]]$ 中写
$$
     \left(\frac{v^{3p}}{c_U}(F(v^{-1},u)-u_*)\right)^{1/p}
               =N(u)+v C(u)+v^2 D(u)+O(v^3) .               \tag{3150}
$$
根由常数项指定。此处独立定义 $C,D$，不需要先识别为 G3132 的两个系数。它们均为多项式，且
$$
 \deg C\le n-R+\lfloor p/r\rfloor,\qquad
 \deg D\le n-2R+\lfloor 2p/r\rfloor .                       \tag{3150a}
$$

确实，G3140a 的 $F$ 是多项式，由逐项反解，分母只能在 $N=0$ 出现。另一方面，$g$ 的首系数为 $c_U s^{3p}$，代入 $x=v/u^R$ 后，根号内等于对 $F-u_*$ 的全部 $pB$ 个 $g$ 根 $g_j(x)$ 所作的乘积
$$
                           \prod_j(1-u g_j(v/u^R)).
$$
来自同一中心的整组在底变量的共轭下稳定，其乘积在 $\mathbb C[u][[x]]$ 中。正组首项一，开根后各阶只可能在 $u=0$ 有分母。第 $i$ 个负组的 $p$ 个根都有 $g_j(x)=\delta_i+c_i x+O(x^3)$，由 G3051。故开根后模 $v^3$ 正是
$$
                   1-\delta_i u-c_i u^{1-R}v .
$$
这是在有理系数域中先开根再取前两阶所得。于是 $C,D$ 在一切非零点都正则，再用第一种分母估计排除零点的极点。

## G3150b　无穷处的界

原坐标出现的 $s^j g^a$ 满足 $pj-ra\le p$，由将 $g=x^{r/p}\xi$ 代入终式得到。对于 $j=3p-i$，用 $rm=3p-1$ 得 $a\ge pm-\lfloor ip/r\rfloor$。所以 $[H^{3p-i}]F$ 的次数不超过 $pn-Ri+\lfloor ip/r\rfloor$。对 $i=1$ 直接除去常数倍 $N^{p-1}$ 得第一界。对 $i=2$ 再减去常数倍 $N^{p-2}C^2$，用 $2\lfloor p/r\rfloor\le\lfloor2p/r\rfloor$ 得第二界。

若 $r>3$，由 $p/r=R-(n-1/r)/3$ 和 $3\nmid n$，这两界分别为 $\lfloor 2n/3\rfloor$ 与 $\lfloor n/3\rfloor$。取 $n=2,r=2$ 时第二界为一，不能当作常数使用。
