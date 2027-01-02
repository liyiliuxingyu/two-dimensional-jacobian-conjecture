# 先补全多中心误差的依据

## G5728a　需要重新检查的引用

[G5680](../outer-parity-20261231/evenresult88.md) 的结论只涉及 [G5248](../branch-moments-20261231/slopes83.md) 指定的真实偶次坐标模型。本卷先独立复核从 [G5626](../split-centers-20261231/invariant87.md) 到该结论的局部步骤，把此前的中心分离及半周平移排除当作明确输入。以 $b$ 为临界参数，$w_0=b^2-cb^4$，取
$$
       T=(V^\circ/a_0)^{1/N},\qquad
       T_0=(G(w_0)/a_0)^{1/N},\qquad B=4z+1 .
$$
其中 $a_0$ 是第一坐标的首系数，以免与后面的奇数 $a$ 混淆。

[G5659](../outer-parity-20261231/oddvanish88.md)、[G5674](../outer-parity-20261231/presenthead88.md) 的非外侧误差沿用 [G5134](../outer-cycles-20261230/outererrors81.md)。该处所在的推导先按 [G5125](../outer-cycles-20261230/innerreview81.md) 取唯一中心，直接引用不足以说明任意多个中心的情形。这里把所需的推广写全。它依赖 [G5570](../split-centers-20261231/firstnoise87.md) 的逐根估计，不需要先断言所有中心都能整簇选取。

## G5728b　统一目标

设选取若干完整的普通几何分量。取任意常系数多项式 $P_k(w)$，次数 $k\ge1$。要证明所选非外侧支给出的和为
$$
                 A_k(w_0)+O(b^{4k-B}),\qquad
                         A_k\in\mathbb C((w_0^{-1})).
$$
只在 $1\le k\le z$ 使用。这里的主部可以有负幂，唯一须知的是它在 $b$ 上为偶函数。
