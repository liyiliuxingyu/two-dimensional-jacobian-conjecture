# 远观察点的等模线积分趋零

## G3875a　切回一般中间层

本组回到 G3808 的 $2p<n<3p$。从此仍用 $U$ 表示高次坐标，$V$ 表示低次坐标。无须 $b=1$，无须反向变换串。我们将补强 [G3766](../split-scales-20261230/levelcurve64.md) 的等模线估计，以便在真分歧轴上同时比较不同圆柱给出的多项式部分。

设 $\mathcal P$ 为任意 $N$ 次多项式，$N\ge1$，$\Gamma=\{|\mathcal P|=R\}$ 为光滑等模线。置
$$
                \lambda=(|\mathcal P(z_0)|/R)^{1/N}\ge2 .
$$
对 $z\in\Gamma$，把 $\mathcal P$ 按根 $\alpha_i$ 分解。至少有一个因子满足
$$
                  |z-\alpha_i|\le |z_0-\alpha_i|/\lambda .
$$
否则将与乘积比相矛盾。于是 $\Gamma$ 被这 $N$ 个闭圆盘覆盖。

## G3875b　盘的尺度直接消掉

在半径 $r_i=|z_0-\alpha_i|/\lambda$ 的第 $i$ 个盘内，任一水平或竖直直线与等模线交点至多 $2N$ 个。按两坐标的总变差估计，盘内弧长至多 $8Nr_i$。而 $|z-z_0|\ge(\lambda-1)r_i$。允许重复计入各盘的重叠部分，得
$$
               \int_\Gamma\frac{|dz|}{|z-z_0|}
                         \le\frac{8N^2}{\lambda-1}.           \tag{3875}
$$
常数与根的位置和重数无关。[G3766](../split-scales-20261230/levelcurve64.md) 的近观察点情形仍保留，用来处理目标坐标有界的弧。
