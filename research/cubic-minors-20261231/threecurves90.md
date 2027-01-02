# 每个多项式参数成员至少占多少

## G5882a　保留非结点的可能

若 G5878 的一个成员有本原多项式参数，其仿射正规化余长之和为 $h=m-1$。事实上坐标环用 $1,Y,Y^2$ 在 $\mathbb C[X]$ 上展开，各首次数模三不同，缺数恰为 $\langle3,m\rangle$ 的缺数。对每个奇点 $p$ 记支数为 $n_p$、余长为 $\delta_p$。由 [G5344](../translated-contacts-20261231/polarlength84.md) 和 [G5345](../translated-contacts-20261231/onlynodes84.md)，
$$
   \mu_p=2\delta_p-n_p+1,\qquad
   \mu_p\ge(n_p-1)^2,\qquad
   \mu_p-1\le3(\mu_p-\delta_p).
$$
最后一式等价于 $\mu_p\ge3n_p-5$，因为 $(n_p-2)(n_p-3)\ge0$ 成立。这里没有要求所有奇点都是结点。

## G5882b　与全局总量比较

置 $\mu=\sum_{p\in I}\mu_p$，$\lambda=\mu-h\ge0$。则 G5881 的计数给出
$$
 \begin{aligned}
   C_{ab}&=\mu(\mu-1)-2\sum_{p\in I}(\mu_p-1)\\
         &\ge h(h-1)+\lambda(2h+\lambda-7)
                      \ge (m-1)(m-2).
 \end{aligned}
$$
最后一步用 $h\ge3$，当 $\lambda>0$ 时它至少为一。由于每个 $C_{ab}$ 非负，有多项式参数的成员数至多
$$
                     \frac{2(2m-3)}{m-1}=4-\frac2{m-1}<4 .
$$
所以至多三条。这里按所有斜率与截距一起计数。
