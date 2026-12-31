# 任意两层之间的短边增长有间隔

## G6667a　底坐标独立时

固定 $K\subsetneq I\subseteq J\subseteq L$。由 G6664，$t_I$ 拉回后在 $X_J$ 正则，故为 $\mathbb C(t_J)[w_J]$ 中的多项式。若 $t_I,t_J$ 代数独立，写
$$
                       a=\deg_{w_J}t_I=[J:\mathbb C(t_I,t_J)]>0 .
$$
在该多项式环中，$D_{t_I}=\partial_{w_I}$ 所对应的 Hamilton 导数使 $w_J$ 次数至多增加 $a-1$。将它对 $U$ 施行 $n_I$ 次，得
$$
                  aD_I\le n_J+n_I(a-1).
$$
因此
$$
                   \boxed{\quad B_J\ge B_I+a(A_I-B_I)\ge A_I.\quad}
$$
这把 [G344](../contact-20261220/shrink20.md) 的原平面上层比较用于两个都允许非平面的开集。

## G6667b　底坐标相关时

此时 $t_I\in\mathbb C(t_J)$，又 $X_J$ 上 $t_J$ 取遍所有有限值，故 $t_I=f(t_J)$，其中 $f$ 为多项式。面积给
$$
                 w_I=\frac{w_J+R(t_J)}{f'(t_J)}
$$
且 $R$ 为有理函数。于是 $J=I(t_J)$，$d=[J:I]=\deg f$。逐项比较 $U$ 的最高纤维项，得
$$
                B_J=B_I,\qquad A_J=B_I+d(A_I-B_I).
$$
故任意两层不是短边相等，就是上层短边至少达到下层长边。这里的 $B_J$ 从 $W_J$ 自身定义，无须先知道 $J$ 是否有平面图。
