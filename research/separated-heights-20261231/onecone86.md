# 复核相交树上唯一的补点

## G5552a　圆的并和二分图有不同的秩

复查 [G5367](../translated-contacts-20261231/mismatched84.md) 和 [G5414](../extra-meridians-20261231/finiteouter85.md)。在 [G5380](../translated-contacts-20261231/tree84.md) 已得到树的前提下，两族共 $2\delta$ 个圆，相交点共 $2\delta-1$ 个。前一数是二分图的顶点数，后一数才是圆的并 $K$ 作为一维复形的顶点数。在 $K$ 中每个顶点的价为四，故其欧拉数为 $1-2\delta$。

取小正则邻域 $W$，记亏格为 $u$，边界数为 $b$。于是 $2u+b-1=2\delta$。由 [G5365](../translated-contacts-20261231/matrixunit84.md)，圆的交数矩阵有秩 $2\delta$，而这些交数已在 $W$ 内实现，故 $2u\ge2\delta$。所以 $b=1$ 且 $u=\delta$。

## G5552b　把角数也数一遍

补回穿孔，$W$ 的外部只有一个连通部分，欧拉数为一，是盘。故 [G5378](../translated-contacts-20261231/rectangles84.md) 的矩形拼接只有一个顶点类。全部 $2\delta-1$ 个矩形各给四个直角，补点的锥角为
$$
                             2\pi(2\delta-1).
$$
即使 $\delta=1$，这个平坦点也带标记。若忘记标记，导数为单位阵的平移可以没有有限阶。这里保留标记是必要步骤。
