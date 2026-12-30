# 排除所有共同补线

## G4051a　按对合方向选择一条线

假设 G4050 的 $C$ 不空。由 $f^\iota=f^{-1}$，可以在一对互换的补线中选出 $B_j$ 使 $\operatorname{ord}_{B_j}f\ge0$。若该线受对合保持，则此阶为零。在 $B_j$ 的一般点
$$
         \operatorname{ord}_{B_j}F
          =\operatorname{ord}_{B_j}\Omega-m R_j-l_j <0 .
$$
这里 $R_j>0$ 是 $x$ 的极阶，$l_j=\operatorname{ord}_{B_j}\omega$。由[G3934](../volume-form-20261230/logform66.md)，$\Omega$ 仅在逐点固定的曲线上有单零。若 $l_j=0$，该线为普通竖直直线，不可能逐点固定，见[G3943](../volume-form-20261230/fixed66.md)。若 $l_j>0$，则 $mR_j+l_j\ge2$，所以仍为严格负阶。

## G4051b　两个倒数都会有有限值

在 $k=4$ 时，$F=f-1$ 无极，立刻矛盾。在 $k=5$ 时，由 $F=b(f-1)$ 得 $b$ 必有极。于是 $S=1/b,T=f/b$ 在该线一般点都正则并为零。将其赋值环映到 G4050 的仿射平面，再映回 $Z$。这与原映射在分式域上一致，在闭点一个给 $o$，另一个给 $B_j$ 的一般点，违反分离性。

故 $C$ 为空。由 $t:X\to\mathbb A^1$ 满，$B_1$ 必为普通线。其上的外积 $\omega$ 无极无零，得到
$$
               m=e=k-3,\qquad Z\setminus L=\mathbb A^2_{S,T}.
$$
特别 $Z$ 光滑，$k=5,m=1$ 已不再保留。
