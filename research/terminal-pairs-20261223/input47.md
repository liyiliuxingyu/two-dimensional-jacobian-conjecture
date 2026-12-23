# 重新检查两端首式是否相同

## G1842a　保留两个整数参数

取 [G1700](../odd-moments-20261222/both45.md) 的双底值图。高重底值各自首次分裂为 $(1,2c-1)$，没有低重根，$u=M=2$。先假设端点对称 $\eta=1$，允许 $r_0=0$，撤去 [G1796](../critical-axis-20261223/strictgap46.md) 使用的 $C=2$。记
$$
 \begin{gathered}
 c=A+C+1,\quad B=2c,\quad k=B-1,\qquad A\ge3,\ C\ge2,\\
 d=2L+kr_0,\quad \tau=L+cr_0,\quad k\tau=cd-L,\quad
       \gcd(d,L)=\gcd(d,\tau)=1,\\
 \{qL,pL\}=\{Ad-\tau,Cd\},\quad p>q>1,\quad S=p+q,\\
         L\mid C,\quad L\mid2A^2-1,\quad
                 SL=(c-1)d-\tau .
 \end{gathered}                                                 \tag{1842}
$$
这些输入来自 [G889–890](../single-20261221/rotation35.md) 和 [G1705](../odd-moments-20261222/two45.md)。第二条互素性用 $d=2\tau-r_0$ 和 $\gcd(L,r_0)=1$。本卷将重根终点的多项式次数与两个目标的次数参数分开。

## G1842b　两个目标与两个端点

按 [G1399](../heights-20261222/contrast41.md)，$U,V$ 为 $R$ 的 Laurent 多项式，关于 $x$ 首一，次数分别为 $Bq,Bp$。两式在 $(x,R)\mapsto(-x,-R)$ 下不变，并且
$$
           R J_{x,R}(U,V)=\kappa_0(R-R^{-1})^{B-3},
                            \qquad \kappa_0\ne0 .
$$
将 $R=1/w,w$ 依次称为正、负两端，以下 $\Delta$ 永远指正端减负端。
