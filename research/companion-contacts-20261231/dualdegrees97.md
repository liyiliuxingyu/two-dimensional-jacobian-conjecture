# 切线族参数的重复次数

## G6428a　固定二次极化和唯一横极轴

保持 $R$ 非一次，$k>E,\ r_F=2$，不再假定有任何真下降。令 $a=[L:F_x]$。由 [G6314](../conjugate-traces-20261231/depblock96.md) 与 [G6315](../conjugate-traces-20261231/fixcorner96.md) 有 $a\mid E$，并有次数 $a$ 的首一多项式 $P_x$。对一般 $c,c'$，G6421 及 [G6339](../conjugate-traces-20261231/ordinarylines96.md) 给出
$$
            \ell_c=\ell_{c'}
                \quad\Longleftrightarrow\quad P_x(c)=P_x(c').
$$
从左至右利用截面相等必有相同目标像，反向利用 $F\subseteq F_x$。故 G6419 的参数化经过 $w=P_x(x)$，而 $w$ 是对偶曲线正规化上的一次参数。确实两映射的一般纤维相同，因而在 $\mathbb C(x)$ 中给同一个子域。

## G6428b　次数

写 $h=\deg B_*^\vee$。参数 $c$ 的齐次坐标代入 $\mathcal P$ 得次数 $k$ 的截面向量，无公共因子，因 G6419 已排除零截面。因此
$$
                   k=a h .
$$
相应直线和固定线 $\Lambda$ 的交点由 $Q_0(x)$ 标记。作为一般 $w$ 的函数，记为 $\chi(w)$，允许对边界坐标作分式线性换元。故
$$
            Q_0=\chi\circ P_x,\qquad m=a\mu,\quad \mu=\deg\chi.
$$
若某个极限直线恰为 $\Lambda$，需由有理延拓定义交点参数，不能直接套任意两条线的求交公式。
