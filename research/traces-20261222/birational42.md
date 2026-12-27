# 在原源上的双有理图

## G1467a　极轴与正则性

由 [G1371a](../heights-20261222/uniqueaxis41.md) 或 G255c，$b_0=1$，唯一横极轴的指数为五，$s=1/X$ 为横参数。平移轴参数后可写
$$
            X=1/s,\qquad
            Y=\sum_{j=2}^5\kappa_j s^j+s^6 w+\gamma s^7 .
                                                               \tag{1467}
$$
两目标都属于 $\mathbb C[s,w]$。置 $V=X^7Y-\gamma$。对 $P,Q$ 分别写 $r=3,2$，和 G1450 相同，$s^j V^i$ 的逐项限制为
$$
           j\le7r,\qquad j-i\le r,\qquad
                 [s^{7r}]=c_r(V+\gamma)^r V^{6r}.
$$
第二式由 $V=\xi/s$ 代入 G1466 的终点。此时 $1/Y=s^{-7}/(\gamma+\xi/s)$，$X$ 减去相应首项后在 $s^{-2}$ 上给出 $\xi$ 的非零倍数，终点公共极阶 $1/7$ 放大七倍。

## G1467b　系数

代入 (1467)，$V=w/s+\sum_{j=2}^5\kappa_j s^{j-7}$。如 G1452b，贡献 $s^a w^b$ 的项须满足 $a\le r,\ a+b\le7r$。故仍有 (1452)，此处写 $D=d_3,\ H=G$。则
$$
   \deg D=18,\quad \deg H=12,\quad \deg F\le13,\quad\deg E\le14 .
$$
前两项来自 $j=7r,i=6r$，没有相消。外积给 $P_s Q_w-P_w Q_s=\lambda s^4$，故
$$
                        2D'H-3DH'=c\ne0 .                     \tag{1467a}
$$
本节 $c=-\lambda$，$D$ 是关于 $w$ 的多项式。
