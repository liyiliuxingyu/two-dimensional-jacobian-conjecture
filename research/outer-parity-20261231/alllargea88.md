# 仅剩一种归一化降次数

## G5662a　合并已分开的范围

在 [G5248](../branch-moments-20261231/slopes83.md) 的真实偶次模型中，若普通部分可约，则令 $g=\gcd(s,2t)$，必有
$$
                \boxed{\,8g\mid t,\qquad \mu=4g\,}.
$$
先用 [G5626](../split-centers-20261231/invariant87.md) 及 [G5627](../split-centers-20261231/quartergrid87.md)，得到 $8g\mid t$ 与 $\mu=4ga$，$a$ 为正奇整数。若 $a\ge3$，由 [G5639](../split-centers-20261231/smallall87.md)、[G5647](../split-centers-20261231/endquarter87.md) 只余 $K=0$。G5651 给 $2v\mid d$ 且 $D<M$。G5658 排除没有首次偏离以及偏离在最末行时的情形。G5659 至 G5661 排除其余情形。故只可能 $a=1$。

## G5662b　写回原参数检查可行性

$\mu=4g$ 时 $g\equiv2\bmod5$，有
$$
           j=(4g+2)/5,\quad z=4gv+(g-2)/5,\quad s=g(4v+1).
$$
例如 $g=2,\ v=1$ 给 $j=2,\ z=8$，只说明这些算术条件非空。即使 $a=1$ 的全部选择都排除，也还须检验普通部分不可约怎样约束原映射。

这项缩小属于手写证明候选。它使用 [G5598](../split-centers-20261231/everyouter87.md) 的中心分离、[G5635](../split-centers-20261231/lastdrop87.md) 至 [G5638](../split-centers-20261231/orderdigits87.md) 的旋转插值以及 [G5642](../split-centers-20261231/invertgrid87.md) 第一条迹。没有独立形式化这些输入，也没有一般反例向此模型的归约。
