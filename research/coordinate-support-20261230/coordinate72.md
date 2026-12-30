# 将一次图线换成任意平面坐标

## G4391a　新的目标与记号

回到 G4373，设 $E=\{1,2\}$，并假定 $p_1=a$ 为任意平面坐标，另一因子为 $p_2=f$。取搭配坐标 $w$，
$$
       \mathbb C[x,u]=\mathbb C[a,w],\qquad
          f=\sum_{i=0}^d A_i(a)w^i,\qquad A_d\ne0 .
$$
两个外积 $\eta$ 和 $da\wedge dw$ 相差常数。若 $d=0$，两条支撑为同一坐标的平行纤维，公共开集的单位生成所确定的底被对合保持，由 [G4015](../conjugate-axis-20261230/onefactor67.md) 最多一条，矛盾。故 $d\ge1$。两曲线不交给 $f(0,w)=c\ne0$。

这里不假设 $a$ 对 $u$ 一次，也不假设 $\deg_a f$ 的首项为常数。以下对 [G4316](../quartic-support-20261230/oneline71.md) 至 [G4330](../quartic-support-20261230/ratio71.md) 的每一处投影换元重新检查。

## G4391b　新底不能被保持

记 $a'=a^\iota,\ f'=f^\iota,\ w'=w^\iota$。若 $a'\in\mathbb C(a)$，则对合在该域为一次分式，在 $\mathbb C(a)(w)$ 中 $w'$ 对 $w$ 也为一次分式。故 $\mathcal J=(da'/da)\partial_w w'$ 或与 $w$ 无关，或在有限处有极点。但 $\mathcal J=C a^{e_1}f^{e_2}$ 对 $w$ 为正次数多项式，矛盾。因此 $a'$ 的单位表达式中 $f$ 的指数非零。
