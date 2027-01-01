# 严格在外时两个原目标的首项

## G7133a　盘外的常数因子也要比较

若 G7132 的 $D_*$ 与所遇末组都严格包含而不相等，取一般常数 $\ell,f,g$，将 $P-\ell,F-f,G-g$ 关于 $y$ 分解。在每个底值的同一末组内，它们的根数之比都是 $1:U:V$，$U=ug_0,V=vg_0$，见 [G6919](../simple-directions-20270101/verticalends103.md) 和 [G7075](../paired-branches-20270101/saturated105.md)。纵首系数也按同样的幂次相配，见 [G7052](../paired-branches-20270101/rationalweight105.md)。

对 $D_*$ 内的每个末组，全部根缩为同一剩余值，故其对应的首因子按此幂次相配。在 $D_*$ 外的每个末组，所有根与 $D_*$ 的距离严格大于两盘尺度，贡献的常数首因子也按相同幂次相配。相乘可知在 $\tau$ 中有
$$
       F=\gamma P_0(Y)^U\tau^{-U}+O(\tau^{1-U}),\qquad
       G=\delta P_0(Y)^V\tau^{-V}+O(\tau^{1-V})
$$
且 $\gamma,\delta\ne0$。所减常数不影响这些正极阶。

## G7133b　首项相消迫使严格差

上述两个首式的外积在 $\tau^{-U-V-1}$ 的系数为零。但
$$
       dx\wedge dy=m\tau^{-C-1}d\tau\wedge dY
$$
在自由圆盘坐标上成立，$dF\wedge dG$ 是它的非零常数倍。因此 $C<U+V$。结合 G7132 得知 $\lambda_*=0$ 当且仅当 $D_*$ 等于一末组。

在严格情形下，回到 $q$ 自由且 $p$ 趋于无穷的代入，即得 $F=\gamma p^U+O(p^{U-1})$，$G=\delta p^V+O(p^{V-1})$，两首系数均与 $q$ 无关。
