# 首系数有多个根时的取等条件

## G3973a　一条极轴

假设 $L$ 至少有两个不同的有限根。由 [G245](../rulings-20261219/moving18.md)，微分方程的多项式解 $R$ 不可能为一次，故 $d=\deg L/n=\deg R$ 是整数。用 [G246](../rulings-20261219/norm18.md) 的 G246c 得
$$
       d\ge3,\qquad t^{-1}(\infty)_{\rm red}=D,\qquad
        \operatorname{ord}_D t=-1,\quad \lambda_D=d-2,
                \qquad\deg V|_D=n .
$$
这里 $D$ 是真轴。因为 $\iota^*\omega$ 在 $Z$ 余维一无极，$H$ 在 $D$ 上的带符号极阶至多 $d-2$。[G243](../rulings-20261219/hamilton18.md) 对 $H$ 给出
$$
       d-2\ge s(1-d)+\deg H_0-s,\qquad
                    \deg H_0\le(s+1)d-2 .                   \tag{3973}
$$
若末式等号成立，$\iota D$ 不是真轴。

## G3973b　两种图都达到上界

当 $a=0$，[G3965](../volume-form-20261230/invariants66.md) 给 $\ell d\le m+\ell+1$。与 G3972 及 (3973) 相比，
$$
   s(\ell+1)+(s+1)m+2\ell
                  \le(s+1)\ell d\le(s+1)(m+\ell+1).
$$
两端相差 $1-\ell$，故 $\ell=1,\ d=m+2$，处处取等。

当 $a\ne0$，由 $d\le v+2$ 及 (3973) 得 $d=v+2$，仍取等。特别 $H$ 在 $D$ 的极阶恰为 $d-2$。还因 $D$ 是唯一极轴，$t$ 与 $T$ 独立，$\iota D$ 必支配 $t$。否则 $T$ 在一般 $t$ 直线上没有有限极点，而在无穷取有限值 $\beta$，只能为常数。
