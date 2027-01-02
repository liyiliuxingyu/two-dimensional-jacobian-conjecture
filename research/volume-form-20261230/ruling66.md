# 取第二个直线纤维化只用低次坐标

## G3895a　先选圆柱再看轴

沿用 [G241](../rulings-20261219/ruling18.md) 的几何输入，$X$ 是光滑仿射面，有原平面的支配态射，且 $\omega=d(V\,dU)$ 处处无零。取满的仿射直线纤维化 $t:X\to\mathbb A^1$，一般纤维坐标 $y$ 满足 $\omega=dt\wedge dy$。因而 $D_t=\{t,-\}=\partial_y$ 在 $\mathcal O(X)$ 上局部幂零。这里 $\{F,G\}\omega=dF\wedge dG$。

令 $n_V=\deg_y V$，$d_V=\deg_t[y^{n_V}]V$。按 [G244](../rulings-20261219/axis18.md) 有 $n_V\ge2$。可选 $t$ 使 $d_V\ge n_V$。非平面时至少有一个退化值，用 [G243](../rulings-20261219/hamilton18.md)。平面时对低次坐标 $V$ 用 [G247](../rulings-20261219/rectangle18.md) 的源坐标矩形化，首项一个线性因子时反复降次直到两个因子。一次坐标将导致次数一的三角逆。两个因子时取长边为底即可。该步骤不需要先识别高次坐标的首项。

## G3895b　延拓到射影底

由 [G244](../rulings-20261219/axis18.md)，$t$ 延为 $Z\to\mathbb P^1$ 的态射。每条真轴竖直，因为 $X$ 中任一仿射直线纤维分量在 $Z$ 内已闭，一般纤维不能新增补点。无穷纤维只含极轴，非空。令
$$
        I_\infty=\{i:t(D_i)=\infty\},\quad
        R_i=-\operatorname{ord}_{D_i}t,\qquad
                     B=\sum_{i\in I_\infty}R_i K_i .
$$
由 [G3877](../double-model-20261230/uniformaxes65.md) 有 $\deg(V|_{D_i})=qK_i$。在一般 $V$ 上数 $t$ 的极点得 $n_V=qB$。
