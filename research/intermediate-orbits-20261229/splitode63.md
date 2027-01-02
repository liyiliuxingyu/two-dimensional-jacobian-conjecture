# 分裂处不等于一的重数积

## G3717a　重新检验微分式

令 $\nu=j/W$。在 G3716 的代入后，$dU\wedge dV=-df\,s^{j-1}ds\wedge dZ$，这里 $df$ 表示两个整数 $d,f$ 的乘积。取 $Y=U^{1/(pW)}=\lambda(Z)s+\cdots$。固定 $Y$，得
$$
       \partial_Z V= -\frac{df}{pW}Y^{1-pW}s^{j-1}\partial_Y s .
$$
取 $Y^{j-pW}$ 项，其系数在 $V$ 中记为 $b(Z)$。于是 $F=-pW\lambda^j b/(df)$ 满足
$$
                       F'-\nu\,\frac{H'}{H}F=1 .             \tag{3717}
$$
$F$ 有理，因为换用首一变量 $Y/\lambda$ 后系数有理，且 $\lambda^{pW}$ 有理。该步骤是 [G247](../rulings-20261219/rectangle18.md) 的外积方法，底系数只需有 Laurent 展开。

## G3717b　根与次数

$F$ 不能在有限处有极点，因为最低次项乘负阶减去非负数不能相消。$H$ 的每个不同根都是 $F$ 的单根，若重数为 $m$，比较常数项得 $m\nu\ne1$。故 $F$ 次数至少二，无穷首项给
$$
                          \deg F=M\nu=1+fJ/W .
$$
对 $f$ 次单位根作 $\zeta^{-1}F(\zeta Z)$ 的平均仍满足 (3717)，所以这个次数模 $f$ 余一，$s_0=J/W$ 是正整数。又 $s_0\ge a$，由至少 $fa$ 个不同根及 $L>0$ 时的额外零根得到。$L=0$ 时按约定 $f>1$。
