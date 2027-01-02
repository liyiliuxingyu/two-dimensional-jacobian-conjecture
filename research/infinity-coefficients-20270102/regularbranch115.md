# 任意更高消失阶的一组检验模型

## G7843a　走到截断的最后一个常数

令 $l\ge2$，取 $h>1$ 为 $l$ 的任意因子，取 $p\ge2$ 且 $\gcd(p,l/h)=1$。令
$$
      q=lp-l/h,\quad M=hp,\quad L=hq=l(M-1),\quad \nu=q/p .
$$
因 $\gcd(p,q)=1$ 且 $p\ge2$，$\nu$ 不是整数。又 $\nu=l(1-1/M)>1$。这里无须 $l-1<\nu$，例如 $l=6,h=p=2$ 时 $\nu=9/2$。

取
$$
       F=s^M+Xs,\qquad
       G=\sum_{j=0}^l \binom{\nu}{j}X^j s^{L-j(M-1)} .
$$
每个指数均非负，末项纵次恰为零。轴限制为 $(s^{hp},s^{hq})$，其参数次数恰为 $h$。

## G7843b　逐次检查雅可比

记 $c_j=\binom{\nu}{j}$。在 $0\le j<l$，$X^j$ 的系数为
$$
     s^{L-j(M-1)}\big((L-Mj)c_j-M(j+1)c_{j+1}\big)=0
$$
因为 $L=M\nu$。在 $j=l$，没有下一项，得到
$$
                  F_XG_s-F_sG_X=-l c_l X^l .
$$
$\nu$ 不是整数，故 $c_l\ne0$。这包括 [G7839](criticalhigher115.md) 的 $l=h=p=2$。
