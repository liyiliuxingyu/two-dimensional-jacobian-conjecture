# 任意极阶的双图曲面与纵向二次投影

## G6571a　重新提出一般问题

设 $m\ge2$，$H(z)=\sum h_i z^i$，$h_0\ne0$，$\deg H<m$。考虑
$$
             S_{m,H}=\{Z^2=H(z)^2-z^m u\},\qquad
                   \omega=\frac{dZ\wedge dz}{z^m}.
$$
两张图的坐标为 $v=(Z+H)/(2z^m)$ 和 $v'=(Z-H)/(2z^m)$，底坐标都是 $z$。与 [G6519](../conjugate-intersections-20261231/generators98.md) 同样计算，图覆盖整个光滑曲面，且 $\omega=2dv\wedge dz=2dv'\wedge dz$。当 $\omega$ 正合，G6533 的留数证明逐字给 $h_{m-1}=0$。以下总取 $\deg H\le m-2$。

设 $S_{m,H}$ 上有一对正则函数 $P,Q$ 满足 $dP\wedge dQ$ 为 $\omega$ 的非零常数倍。给定到原域 $L=\mathbb C(x,y)$ 的嵌入，$P,Q$ 在原平面上是多项式，行列式为非零常数。故 $z\in\mathbb C[x,y]$，由 G6531。

## G6571b　额外的两个条件

本组推导再要求以下条件。

1. $z,u,Z\in\mathbb C(x)[y]$，且 $\deg_y z=2$。不预设 $\deg_y Z$ 或 $\deg_y u$。
2. 在一般 $x$ 的线上，$z=0$ 的原像遇到 $Z=H(0)$ 与 $Z=-H(0)$ 两个分量。

下面将证明这时 $H$ 必为常数，并在适当剪切后确定整个域嵌入。这里的二次指底函数 $z$ 的纵次数，可能与系数曲面自交数不同。
