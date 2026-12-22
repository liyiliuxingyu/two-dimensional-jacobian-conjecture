# 不用普通图的次数障碍

## G888a　只剩一条有限的整除要求

归纳 G885–887。若 (878a) 成立，$p\ge3$ 奇，$d\ge1$，$\deg P=2d,\ \deg Q=pd$，$h\sim\lambda X^s,\ s\ge0,\ \lambda\ne0$，则必有
$$
 \begin{gathered}
    G\sim g X^\gamma,\quad g\ne0,\qquad 1\le\gamma<2d+2s,\\
      j\gamma=(p+1)s+1-d\quad
                         \text{对某个 }1\le j\le (p+1)/2 .
 \end{gathered}                                                \tag{888}
$$
特别 $d\le(p+1)s$。这也排除 $s=0$ 的所有输入。此处有意保留 $s\ge0$，不讨论趋于零的中心。

## G888b　更短的应用路径

在 G884 中，次数参数恰为 $k=p+3$。回到 G863 的最高齐次部，$z=X+\alpha w+\beta$，故低次目标的最高部为非零常数乘
$$
                   X^{2k}(X+\alpha w)^2 .
$$
所以 $\deg P=2k,\ \deg B=2k+1,\ h\sim-X/\alpha$。高次目标相同计算给 $\deg Q=pk$。现在 (888) 直接要求 $k\le p+1$，矛盾。该路径不需要先构造 $T,f$ 或检查临界截面在普通图的极限。

(888) 是一般的二次与奇次单变量结论。其应用仍要求行列式恰为 $c w^{p+1}$。例如 (762a) 的输入对纵变量虽有二次、三次，但行列式右端含有其他各次项，不可引用这里的排除。
