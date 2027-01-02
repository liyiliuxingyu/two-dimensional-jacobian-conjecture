# 同时显示两种纤维的光滑曲面

## G7154a　两张乘积曲面的共同模型

由 G7152，将 $\mathbb P^1_x\times\mathbb P^1_y$ 和 $\mathbb P^1_P\times\mathbb P^1_T$ 按分式域识别。采用 [Stacks Project 第 54.17 节](https://stacks.math.columbia.edu/tag/0C5Q) 的光滑曲面双有理分解，取一张光滑射影曲面 $X$，到两张乘积曲面的态射都由有限次点吹起组成。对后面需要的有限多个有理函数，可再用同节所引的有理映射消解，逐一使其给出到射影直线的态射。进一步点吹起保留前面已得到的态射。

用 $x,y$ 这张图看，原边界 $x=\infty$ 与 $y=\infty$ 的全逆像支撑是树，记为 $\mathcal D$。每次在边界光滑点吹起加一叶，在交点吹起细分一条边，其余点不改变这张图。$P$ 是原平面多项式，故 $P=\infty$ 的支撑包含在 $\mathcal D$ 内。

## G7154b　两种连通性缺一不可

用 $P,T$ 这张图看，$P=\infty$ 的支撑是从一条重数一的射影直线经点吹起得到的连通树，记为 $\mathcal F$。在 $\mathcal D$ 中它是连通子树，两个 $\mathcal F$ 顶点之间在 $\mathcal D$ 中的唯一路径全部属于 $\mathcal F$。

原 $y=\infty$ 线的严格变换记为 $Y_\infty$。它在 $\mathcal F$ 中的重数是 $B/g_0\ge2$，由 [G248](../rulings-20261219/orders18.md) 存在高重根处的 $0<B_c<B$ 且 [G7060](../paired-branches-20270101/sharpergcd105.md) 给 $g_0\mid B_c,B$。在 $\mathcal D$ 中，位于不同有限底值 $x=c$ 的边界枝条仅经 $Y_\infty$ 相连，因为原先各自只在不同的 $(c,\infty)$ 上方。
