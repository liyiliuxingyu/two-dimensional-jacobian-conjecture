# 使尾项论证包括最小次数

## G5592a　补查 $j=2$

在 [G5557](../separated-heights-20261231/earlier86.md) 中，若 $j=2$ 且平方根的 $w^{-1}$ 项为零，则 $D_*=A-P^2$ 为非零常数。仍有
$$
      (2h-L)(2h+L)=4E+R_0^2 D_*^2(3P^2+4D_*),
       \qquad L=R_0(2P^3+3PD_*).
$$
右侧次数至多四，而 $2h+L$ 的次数为六，故 $2h=L$。在零处 $P(0)^2=-D_*\ne0$，于是 $L(0)=R_0P(0)D_*\ne0$，违反 $h(0)=0$。这里 $h$ 恢复表示 $U$ 的三次首系数。

因此对所有 $j\ge2$，$\sqrt A$ 在 $w^{-1},\ldots,w^{-j/2}$ 中至少有一个非零系数。小次数时用到了零点条件，不能只照抄原来的严格次数差。

## G5592b　$z=j-1$ 也可以使用

令 $m=j/2$，取 $z=j-1$。仍有 $\mu>2s,\ \theta=\mu/2>j+m,\ z+m<s$。在 [G5558](../separated-heights-20261231/projectiontail86.md) 中 $d\le z+m\le2z$，无需先看第三部分。[G5559](../separated-heights-20261231/firstpart86.md) 的第二、第一部分及误差界保持。G5590 允许补轴，所以按 [G5561](../separated-heights-20261231/newweights86.md)、[G5562](../separated-heights-20261231/weightedcount86.md)，此区间若有无外侧支的组，必选全部有界支，且补齐后有 $\mu$ 个同尺度根。
