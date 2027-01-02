# 极阶超过外边公因数会产生局部亏格

## G7272a　用零亏格的邻点特征

在 [G7216](../balanced-disks-20270101/vertexgenus107.md) 的公式中，$V$ 的极重数和各邻点重数原来都被 $b_c$ 整除。将它们同时除以 $b_c$ 后，循环覆盖亏格和也除以 $b_c$，因为公式关于各权及其最大公因数齐次。新权仍满足相邻整除。记新亏格和为 $q$。

若 $H>\gamma$，朝外这条边的公因数 $\gamma$ 严格小于 $H$，故是一个分歧值。若 $q=0$，由 [G7218](../balanced-disks-20270101/localbranch107.md) 必恰有两个分歧值，其两条边的公因数都应等于 $\eta$。然而 $\eta<\gamma$，矛盾。于是
$$
                H>\gamma\quad\Longrightarrow\quad
                                q\ge\eta\ge1 .
$$

## G7272b　代回一个底值的实际代价

$V$ 属于 $c$ 的极方向，故 [G7240](../balanced-disks-20270101/regional107.md) 中 $q_c\ge b_c q$。从而
$$
              H>\gamma\quad\Longrightarrow\quad
                     L_c\ge B_0+g_c-2b_c+2b_c\eta .
$$
特别若想让 $L_c=B_0$，G7256 已迫使 $\gamma=2$，此处再要求 $H=\gamma$。沿 G7266 有 $H=2f(d-1)$，且 $d\ge2$，故只能 $f=1,d=2$。

这个论证也适用于 $\gamma>2$，并不只为最后的等号服务。它只把第一处分裂占用的亏格列入，其余分裂和内部回路仍可给额外贡献。
