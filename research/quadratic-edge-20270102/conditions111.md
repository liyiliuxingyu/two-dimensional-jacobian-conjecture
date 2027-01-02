# 两个方向的首式条件如何推广

## G7545a　暂保留参数为零

撤去 $k=3$，允许 $k\ge3$，但仍取 $a_0=0$，于是 $u=k,v=k-1$。只作 [G7487](../mixed-primitives-20270102/conjectureexit110.md) 的 $c=1$ 缩放。为避免使用最小参数的一次系数，不再要求 $g_1=1$。沿用 [G7458](../mixed-primitives-20270102/qtop110.md) 的横向最高项，在第二张图写
$$
 \begin{aligned}
       F&=z^k A(q)+z^{k-1}M(q)+\cdots,\\
       G&=z^{k-1}D(q)+z^{k-2}U(q)+\cdots .
 \end{aligned}
$$
$A,D$ 的次数为 $3k,3k-3$，最高系数为 $(-1)^k,(-1)^{k-1}$，都在零有单零。第一层的 $M,U$ 各不超过对应的次数界。

## G7545b　由最高项决定的微分

写 $b=[z^{k-1}]Z_*$，允许 $b=0$。按 [G7456](../mixed-primitives-20270102/qshape110.md)，
$$
 \begin{aligned}
       k A D'-(k-1)A'D&=-C q,\\
       k A U'+(k-1)M D'-(k-2)A'U-(k-1)D M'&=-C b.
 \end{aligned}
$$
右端的幂来自 $z^{k-2}(z^k q+Z_*)$。在 $k=3$ 时还原 [G7508](twolayers111.md) 的最高两式。与最小参数不同，$k>3$ 时无法先用四个缺项将首式限定在同一二次数域。
