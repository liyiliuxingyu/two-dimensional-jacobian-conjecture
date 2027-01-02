# 在剩余域只余一个未知系数

## G4613a　末层的具体多项式

置 $y=T^P,\ J=n_i,\ c=c_i,\ d=\delta_i,\ U=(-1)^{D_i}\bar u$。第一族有 $c\ge1$。以
$$
         P_U(y)=\sum_{b=0}^c
           \frac{J!}{(J-2b)!\,b!(4U)^b}y^{c-b}
$$
表示约化多项式。由 [G4465](../digit-edges-20261230/angular73.md) 或 [G4604](../punctured-graphs-20261230/divisiontest74.md)，末层 $Z^{-k}$ 排列的初式正比于 $y^{-c}P_U(y)$。确实前面每次过整块都把单位系数余数变为它的负值，$D_i\equiv i\bmod2$。对 $G$ 则用 $P_{-U}$。

记 $P_+=P_U,\ P_-=P_{-U}$。由 [G4597](../punctured-graphs-20261230/terminal74.md) 有 $\Gamma_u=\Gamma_v=\Gamma\ne0$。因此 G4612 的两端式相减时，$N_i/2-c$ 恰好抵消。

## G4613b　唯一未定项的来源

正端点 $T^{P-S}$ 的系数暂记为 $b_1$，包括普通幂级数可能提供的项。由 G4611、G4612，
$$
      [H]_a=T^{-S}\left(\Gamma y
              \left(\frac{P_+'}{P_+}-\frac{P_-'}{P_-}\right)+b_1 y\right).
$$
这里导数相对于 $y$，不是对 $T$ 求导。即使右侧恰为零，公式也成立。$b_1$ 不必从所有正指数的乘积中直接求出。共同因子本身会规定它的值。
