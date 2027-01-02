# 固定括号次序并重算短边不等式

## G6691a　一次符号订正

令 $\omega=dv\wedge dz=dw\wedge dT$，其中 $(T,w)=(t_J,w_J)$。统一按 [G243](../rulings-20261219/hamilton18.md) 取 $df\wedge dg=\{f,g\}\omega$。则 $\{z,\cdot\}=-\partial_v$，$\{\cdot,z\}=\partial_v$。[G6667](../vertical-centers-20261231/gapbetween100.md) 将相应的导数直接记作 $D_{t_I}=\partial_{w_I}$。若沿用旧卷左括号的 $D$，此处应加负号。以下一律用
$$
                  \delta_z f=\{f,z\}=f_w z_T-f_T z_w .
$$
特别 $\delta_z v=1$。[G6669](../vertical-centers-20261231/linearslope100.md) 的固定 $z$ 导数为负号，与此相合。

## G6691b　不等式和取等的首项条件

由 G6688，$z\in\mathbb C(T)[w]$。令 $a=\deg_w z>0$，$C=[w^a]z$。若 $f$ 对 $w$ 次数为 $b$，首系数为 $H$，则
$$
  [w^{a+b-1}]\delta_z f=bHC'-aH'C,\qquad
                 \deg_w\delta_z f\le a+b-1 .
$$
对 $U$ 迭代 $n$ 次得 $n!P(z)$，比较次数即
$$
              aD\le pB_J+n(a-1),\qquad
                  B_J\ge B_I+a(A_I-B_I).
$$
等号成立当且仅当各步最高系数均不消失。一旦某步下降，余步每次仍只能增加至多 $a-1$。因此符号订正不改变原次数界。
