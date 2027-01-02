# 低次纤维的计数只用轴的正规化

## G4220a　此步所需的几何输入

按 [G3895](../volume-form-20261230/ruling66.md)，取 $X=Z\setminus\bigcup D_i$，以下 $D_i$ 表示真轴。假定 $X$ 光滑仿射，满足 [G241](../rulings-20261219/ruling18.md) 仿射直线纤维化的输入。选满射 $t:X\to\mathbb A^1$，一般纤维有坐标 $y$，$dV\wedge dU=dt\wedge dy$。设 $n_V=\deg_y V,\ d_V=\deg_t[y^{n_V}]V$。所需不等式为 $d_V\ge n_V\ge2$。

非平面用 [G243](../rulings-20261219/hamilton18.md) 的退化值结论，平面用 [G247](../rulings-20261219/rectangle18.md) 对 $V$ 的源坐标矩形化。这是按已给的两种情形分别选择 $t$，没有先使用待证的 $X$ 是平面。平面情形也无须在此改变目标坐标。纤维化存在性、退化纤维的结构和矩形化均为明确的前卷输入。

## G4220b　从一般 V 的曲线上取次数

由 [G244](../rulings-20261219/axis18.md)，$t$ 延到 $Z$，每条真轴竖直。在一般 $V$ 上，$U$ 的无穷端由该章极阶不等式排除 $t$ 极点。若 $t$ 在 $D_i$ 的极阶为 $R_i>0$，横截后给 $R_i\deg(V|_{D_i})$ 个极点，按重数计。由 [G3877](../double-model-20261230/uniformaxes65.md) 的 $\deg(V|_{D_i})=qK_i$，得
$$
         n_V=qB,\qquad B=\sum_{R_i>0}R_i K_i>0 .
$$
一般截面可避开所有轴奇点和交点。G4219 给的正规化已足以用多项式计算这些次数。
