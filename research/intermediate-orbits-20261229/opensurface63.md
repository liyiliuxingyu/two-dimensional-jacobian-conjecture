# 为中间曲面构造边界树

## G3681a　外部曲面定理的使用范围

置 $X=Z\setminus\bigcup_i T_i$。本组 $Z$ 光滑仿射，各 $T_i$ 均 Cartier，故 $X$ 光滑仿射。删掉有效 Cartier 除子的开浸入是仿射态射，可在底的开覆盖上检查。$X$ 上 $\omega=dx\wedge dy$ 的拉回处处无零。原仿射平面拟有限支配 $X$，源直线给出覆盖稠密集的非常值仿射直线族。

这里使用复光滑仿射曲面上的定理，仿射直线族支配给出稠密圆柱开集，见 [Dubouloz–Kishimoto 论文摘要](https://www.numdam.org/item/10.24033/bsmf.2692.pdf#page=3)和[定义所在页](https://www.numdam.org/item/10.24033/bsmf.2692.pdf#page=4)。将开集缩成 $B_0\times\mathbb A^1$，$B_0$ 为光滑仿射曲线。其完备模型是射影直线，因为来自源平面的支配有理映射可限制到适当的直线。

## G3681b　不要求解消在整个开集同构

取 $X$ 的仿射嵌入的射影闭包 $X_1$。从 $\mathbb P^1\times\mathbb P^1$ 到 $\bar Z\times X_1$ 的有理映射在圆柱上是开集的图。由 [Stacks 0C5H](https://stacks.math.columbia.edu/tag/0C5H) 在圆柱外依次点爆破得到双有理态射 $p:P\to\bar Z$ 和 $q:P\to X_1$，$p$ 的纤维由[正规性与 Stein 分解](https://stacks.math.columbia.edu/tag/03H0)连通。圆柱上的点在纤维中孤立，故在那里是唯一原像。

圆柱的补集是无穷截面 $H_0$ 和若干竖直纤维经爆破所得的正规交叉树。$P\setminus p^{-1}(X)$ 的曲线组成该树的子图。下一节后再核对子图连通性。
