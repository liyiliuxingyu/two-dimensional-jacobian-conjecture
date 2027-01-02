# 约简低次数为三时的坐标环定理

## G5867a　完整陈述

取复多项式本原参数 $X(u),Y(u)$，次数为 $(3d,md)$，其中 $m>3,\ 3\nmid m$，$d\ge1$。则
$$
    3\in\{\deg_u H:0\ne H\in\mathbb C[X(u),Y(u)]\}
                         \quad\Longleftrightarrow\quad d=1 .
$$
当 $d=1$ 直接取 $X$。反向设 $d>1$。由 G5843 引入第三次元 $t$、两坐标 $R(t),S(t)$ 及降次三次式。$e=\deg S=1$ 时由 G5839 排除。$e>1$ 时用 G5844 取得 $R=A(S)+D$ 的严格次数，$r=d/e$ 为至少二的整数。

## G5867b　各类临界系数的去向

若 $P$ 非常数，$r=2$ 时由 G5852 至 G5859 矛盾。$r>2$ 时由 G5860 至 G5861 排除，也可由 G5846 至 G5850 和 $3\nmid d$ 排除。若 $P$ 为非零常数，G5862 至 G5863 的精确复合矛盾适用。若 $P=0$，则由 G5864 至 G5866 的重根估计矛盾。

这是在 [G5684](../outer-parity-20261231/shortestfunction88.md) 与 [G5529](../separated-heights-20261231/smallroot86.md)、[G5530](../separated-heights-20261231/baseplane86.md) 等近似根结论上的手写证明。无须关于 Keller 映射、非固有值集或特殊三次模型的假设。它没有处理约简低次数大于三的情形。
