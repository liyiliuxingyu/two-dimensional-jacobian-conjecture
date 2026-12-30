# 中间层只需一个稠密圆柱

## G3772a　最大 étale 开集是仿射的

令 $Z$ 为目标平面在 $M_{\rm fld}$ 中的正规化，$X$ 为 $Z$ 到目标有限态射的最大 étale 开集。由 [Stacks 定理 58.29.3](https://stacks.math.columbia.edu/tag/0ECD)，正规概形到域上优秀正则概形的有限型态射，其最大 étale 开集在源上的开浸入是仿射态射。这里目标是复仿射平面，$Z$ 正规且仿射，故 $X$ 仿射。又 $X$ 光滑。

原源平面到目标的态射经过 $Z$，因原平面正规。像包含在 $X$ 中。确实在任一实际点借助 Keller 对的局部逆，得到目标小邻域到相应正规局部部分的全纯截面。同维且正规局部芽不可约，截面的像在该芽上就是全部，故局部无分歧。该支配态射给出稠密的仿射直线族。

## G3772b　无需先确定底曲线缺几个点

对光滑复仿射曲面，用 [Dubouloz 与 Kishimoto 介绍的圆柱定理](https://www.numdam.org/item/10.24033/bsmf.2692.pdf#page=3)，得非空开集 $B_0\times\mathbb A^1\subset X$。底的完备化受源平面的一般直线支配，故为射影直线。取有理坐标 $t$，并在直线因子取 $v$。在一般底上 $dU\wedge dV$ 是单位乘 $dt\wedge dv$，单位在直线因子上为常数。以底函数缩放 $v$ 后得到
$$
 M_{\rm fld}=\mathbb C(t,v),\quad
 U,V\in\mathbb C(t)[v],\qquad dU\wedge dV=dt\wedge dv .
$$
允许缩小 $B_0$，允许对 $t$ 作分式线性变换后相应缩放 $v$。没有要求 $t$ 在 $Z$ 处处定义。
