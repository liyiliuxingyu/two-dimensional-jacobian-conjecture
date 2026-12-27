# 两次局部改动的合法性

## G1180a　逐阶解拉回方程

沿用 G1178，令 $a_0$ 为 $2$ 或 $p$，记 $H_{a_0}$ 为相应的 $\mathcal U$ 或 $\mathcal V$。在 $s^{-a_0}H_{a_0}$ 中，相对第 $j$ 阶即 $s^{-j}$ 的系数为次数至多 $ka_0+j$ 的多项式，且
$$
  [w^{ka_0+j}s^{-j}](s^{-a_0}H_{a_0})
                        =\binom{a_0}j A^{-j}.                \tag{1180}
$$
由原式每个 $f^l y^i$ 在这里给 $j=ul+i-ka_0$，取到次数上界必须 $l=0$，所以只读 $(y+A)^{a_0} y^{ka_0}$。根宽度保证 $j\ge0$。

和 G1171 一样，存在唯一逐阶的多项式系数
$$
 X=w+\sum_{j\ge1}X_j(w)s^{-j},\qquad
 T=s\Big(1+\sum_{j\ge1}G_j(w)s^{-j}\Big),\qquad
             \mathcal U=P(X)T^2,\quad \mathcal V=Q(X)T^p .
$$
每一阶解的是矩阵行 $(P',2P),(Q',pQ)$，其行列式为 $K$。

## G1180b　次数超过界限时

由行列式有
$$
     (T/s)^{S-1}(X_w T_s-X_s T_w)=\rho(s).
$$
在 $j=1,2$，假设较低阶已满足 $\deg X_i\le i+1,\ \deg G_i\le i$。那么
$$
    \deg(P'X_j+2PG_j)\le 2k+j,\qquad
                  \deg(X_j'+(S-j)G_j)\le j .                \tag{1180a}
$$
前式展开 $P(X)$，每次求导降一次，后式中 $w$ 导数也降一次。若超界，两式最高次都要相消，故 $\deg X_j=v+1,\ \deg G_j=v>j$，而且 $v+1=k(S-j)$。
