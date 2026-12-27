# 一次中心的直接换图

## G1612a　首边参数

在 [G247](../rulings-20261219/rectangle18.md) 的矩形中取 $N\ge6$ 偶，$p=N-3,\ q=2$。假定首边公共底是
$$
                 Y(X^{N+1}Y-\gamma)^N,\qquad\gamma\ne0,
                                                               \tag{1612}
$$
允许平移底值和乘常数。置 $B=N+1$。由 G251、G255c，$R=W_{\rm edge}=B,\ \ell=N$，公因数一，故只有这个底值且 $A=BN$。由 [G1371](../heights-20261222/uniqueaxis41.md)，
$$
      X=1/Z,\qquad Y=C(Z)+Z^N t,\qquad
                   2\le\operatorname{ord}C\le\deg C<N .
$$
两目标是 $t,Z$ 的多项式，行列式为非零常数乘 $Z^{N-2}$。

非零轨道的 $J=N^2-N-1=(p+2)N-1$，与 $N$ 互素。由 G256a 无降重，再由 G253b 得 $s_*=v_*=1$，终指数 $2/B$。已知前缀分母为 $B$，首次项之后没有严格中间格点。因此在 $r=Y^{-1/B}$ 可直接代
$$
                 X=a r+\xi r^2,\qquad a^B=\gamma ,
$$
其中 $\xi$ 自由，两个目标关于 $r$ 的极阶分别为 $p,2$。

## G1612b　常数项恰有一个自由参数

从 $Z^{-1}=ar+\xi r^2$ 反演，
$$
  r=\frac1{aZ}-\frac{\xi}{a^3 Z^2}+O(Z^{-3}),\qquad
  t=\gamma Z+\frac{B\gamma}{a^2}\xi+O(Z^{-1}).
$$
这里 $C/Z^N$ 只含负幂。令
$$
                    T=t/\gamma,\qquad w=Z-T .
$$
于是 $T\sim Z$，$w$ 的剩余 $-B\xi/a^2$ 自由。故两个多项式的 $T$ 次数恰为 $p,2$。不需要对 $t$ 预先作常数平移。
