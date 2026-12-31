# 两色支撑之外的无穷轮换数

## G5800a　在分歧轴上计算旋转

对 $\sigma_i$ 的每个非平凡轮换 $a$，G5797 给一条光滑仿射直线，所在曲面沿它光滑。对 $F\circ h-i$ 取法向 $e_a$ 次系数，按 [G5357](../translated-contacts-20261231/normalcoefficient84.md) 在代数标架中得到多项式。由 G5795 在每个结点参数有一个单零，其他有限点无零，即使额外分量穿过亦同。故次数为 $2\delta$，沿无穷小正圈绕数为 $-2\delta$。于是
$$
      \beta|_a=\sigma_i^{2\delta}|_a,\quad
       m_a=(e_a,2\delta),\qquad r_k=e_a/m_a
$$
其中圆括号表最大公因数，$k$ 为该轮换所接横向分量。该轮换循环置换 $m_a$ 个 $\beta$ 轮换。

## G5800b　哪些组完全没有标记

令 $A(k)$ 为两色中所接到 $k$ 的全部非平凡轮换，$T_i$ 为 $\sigma_i$ 的移动支撑。由 G5799 的导数计数
$$
 d_k-1=\sum_{a\in A(k)}(m_a-1),\qquad
 M-s_0-s_1=\sum_k r_k(1-|A(k)|).
$$
$T_0\cup T_1$ 外每个 $\beta$ 轮换自成一个空组，反之亦然。因此空组的总片数为
$$
     M-s_0-s_1+|T_0\cap T_1|\ \ge\ 1+\sum_j s_j
$$
由 [G5389](../translated-contacts-20261231/lowerblocks84.md)。且 $|T_0\cap T_1|=\sum_{|A(k)|\ge2}r_k(|A(k)|-1)$。此交集在无穷端比较，与同一结点的两支支撑不交并不冲突。
