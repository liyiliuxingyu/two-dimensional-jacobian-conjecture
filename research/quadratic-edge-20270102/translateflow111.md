# 平移后的模型有精确相同的行列式

## G7554a　直接核验微分

[G7553](fixadditive111.md) 的变换满足
$$
    d\zeta\wedge d\pi=(z/\zeta)^r dz\wedge dp,\qquad
         \zeta^{2r}\pi\,d\zeta\wedge d\pi=z^{2r}p\,dz\wedge dp.
$$
令 $F^\circ=\zeta^k A(\pi),G^\circ=\zeta^r D(\pi)$。由 [G7545](conditions111.md)，先对 $\zeta,\pi$ 求偏导得到 $-C\zeta^{2r}\pi$，乘以前式，即
$$
              dF^\circ\wedge dG^\circ=-C z^{2r}p\,dz\wedge dp .
$$
与 [G7546](returnp111.md) 的实际目标完全相同。

## G7554b　模型只用于系数比较

若 $r>0$，模型的单项式 $\zeta^k\pi^i$ 可能含 $(z+\epsilon)$ 的负幂。因此不能把它当作已经在原平面正则的候选。它在 $z=\infty$ 有形式 Laurent 展开，最高次有限，逐项对 $p,z$ 求导和比较固定次数都有效。

模型的目的在于提供相同的前两层和相同的二形式。将实际行列式与模型行列式相减时，同一层上由第一层自身相乘产生的二次项会完全相消。
