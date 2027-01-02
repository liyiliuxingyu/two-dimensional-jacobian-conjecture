# 互补因子的另一个重数检验

## G5018a　倒序积

继续 G5017。取几何远点标号集 $J$，$m=|J|$，对应投影 $\alpha_j$。在 $\mathbb C[[s]]$ 中取常数为一的乘积，利用形式对数，
$$
    \prod_{j\in J}(1-\alpha_j s)
          =\exp\left(-\sum_{k\ge1}\frac{s^k}k\sum_{j\in J}\alpha_j^k\right)
          \equiv 1+C s^N\pmod {s^M}.
$$
这里 $2N>M$。若 $m<M$，最高系数非零要求 $m=N$，所有 $\alpha_j^N$ 相同。[G4987](../shift-relations-20261230/weightfiber79.md) 的 $P$ 至多给两个 $s$ 值，并且每个这样的值由 $3N-2M=1$ 唯一确定投影及另一坐标。故 $m\le2<N$，矛盾。

## G5018b　四项式的 Vandermonde 检验

若 $m\ge M$，[G4988](../shift-relations-20261230/projection79.md) 的归一化投影多项式倒序后模 $s^M$ 也只有常数项和 $N$ 次项。除去 G5018a 的因子后仍如此，而剩余次数至多 $M+1$，故余因子至多四个非零项。

在任意非零点，含 $h$ 个不同幂次的非零多项式重数小于 $h$。否则对它依次作用 $(s\,d/ds)^i,\ 0\le i<h$ 再取值，得到以不同幂次为节点的可逆 Vandermonde 矩阵。余因子却保留中心点提供的五重零点。[G5003](../shift-relations-20261230/checkprojection79.md) 的额外重合投影即使被全部除去，也不影响这个矛盾。此次复核确认了只含远支的分量排除步骤。
