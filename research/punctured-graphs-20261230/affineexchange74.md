# 补回两张图同时缺少的点

## G4561a　先保留共同补线

令 $\mathcal D$ 为 $E$ 外的补线之并。它们与 $C_g,C_f$ 均不交，见 [G4292](../quartic-support-20261230/punctures71.md)。$C_g$ 遇 $B_f$ 而不遇 $B_g$，所以 $C_g,B_g$ 两线不交。置
$$
                 \mathcal W=Z\setminus(\mathcal D\cup C_g\cup B_g).
$$
$S,T$ 在 $\mathcal W$ 正则，因 G4560 的两张图漏掉的至多是 $C_f\cap B_f$ 中的有限点。用的是正规曲面的余维二延拓。

反向，由 $Z$ 仿射，G4560 的穿孔平面到 $Z$ 的映射逐个坐标延过有限点。原方程在稠密集上成立，延拓后仍成立。$w=0$ 在 $w'\ne0$ 那张图映到 $B_f$，$w'=0$ 在 $w\ne0$ 那张图映到 $C_f$。所以同时为零的点映到 $B_f\cap C_f$，仍在 $\mathcal W$。两个方向复合均恒等，故 $\mathcal W$ 为整个交换坐标平面。

## G4561b　三个形式都在这张图上计算

由 G4555 及 $\partial_T w=cS^r$，
$$
            \eta=C_{13}w^e\,dS\wedge dT,\qquad
         \iota^*\eta=-C_{13}(w')^e\,dS\wedge dT .
$$
而 [G3934](../volume-form-20261230/logform66.md) 的 $\Omega$ 在这里的除子正是对角线一次。因平面上的单位为常数，
$$
                        \Omega=C_{14}(T-S)dS\wedge dT .
$$
没有假定 $\Omega$ 是前两个形式的常系数线性组合。
