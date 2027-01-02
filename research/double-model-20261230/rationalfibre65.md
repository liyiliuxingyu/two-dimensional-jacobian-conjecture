# 双零根给出至多两处极点

## G3841a　不假设所有纤维不可约

若 $U=f+c_0$，则在函数域中
$$
                 W=(U-c_0+\beta Q)/Q^2,\quad
                     \mathbb C(x,y)=\mathbb C(U,Q) .
$$
由 [G630](../discriminant-20261220/criterion30.md) 的充分方向，解使 $U,-H$ 在原平面成为有非固有值的 Keller 对。简述该方向中本处所需的几点。[G573](../reconstruction-20261220/construction29.md) 的最低幂比较使 $H$ 在 $W,Q$ 上为多项式。旧稿正规环的 $S\ne0$ 图上，$U=f+c_0$，$dU=df$，原体积形式在图上正则。$H$ 若在 $f=c$ 有极点，首极系数只能含 $S$ 严格正幂，固定 $f$ 对 $S$ 求导仍有极点，矛盾。故它在原正规环正则。非固有路径由起始 $x^2 y$ 趋于 $D_0$ 的非零根而 $xD_0(x^2 y)$ 固定给出。

在完备一般 $U$ 曲线上 $Q$ 为有理坐标，$H$ 是 $Q$ 的 Laurent 多项式。故几何亏格为零而 $H$ 至多两处极点。这里并未要求每条特殊纤维不可约。

## G3841b　应用截面论证

非固有的 Keller 对次数大于一。由 [Nguyen Van Chau 定理 1](https://www.impan.pl/shop/en/publication/transaction/download/product/85283#page=2)，对原平面选一般线性源坐标后，各非固有值分量均有两个坐标都非常数的多项式参数。故有限 $U$ 时所有仿射分歧像的 $H$ 均局部有界。[G3668](../intermediate-orbits-20261229/coordinatefamily63.md) 至 [G3671](../intermediate-orbits-20261229/twopunctures63.md) 的补截面、竖直阶和典范矛盾适用，排除上述有理一般纤维。

因此 (3826) 的任一解必有 $q>1$。结合 G3837，$q$ 必为至少三的奇数。
