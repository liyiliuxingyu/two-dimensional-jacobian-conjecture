# 整个齐次第一坐标的排除

## G2696a　不规定第二坐标形状

任取正整数 $A,d$，以 $z=Z/X^d$ 记方向。若
$$
    U=X^{-A}F(z),\quad F\in\mathbb C[z]\setminus\{0\},\quad
    V\in\mathbb C[X,X^{-1},Z],\quad
              dU\wedge dV=\gamma\,d\log X\wedge dZ\ne0,
$$
则 $\deg F\le1$。事实上写 $V=\sum X^i V_i(z)$，比较 $d\log X\wedge dz$ 的 $X^d$ 项，有
$$
           A F V_{A+d}'+(A+d)F' V_{A+d}=-\gamma .            \tag{2696}
$$
特别 $V_{A+d}\ne0$。若 $h=\deg F,\ b=\deg V_{A+d}$，两者不能同时为零。左端最高项系数为两首系数之积乘正整数 $Ab+(A+d)h$。因此 $h+b=1$。一次和常数两种 $F$ 都可直接由 (2696) 给出一个第二坐标。

## G2696b　可用的范围

若 $U=T^t$ 在某个光滑开集上成立，$T$ 正则且 $t\ge2$，则 $T=0$ 处 $dU=0$，也排除同时正则的 $V$。G2696a 还允许 $F$ 只有单根且不是整幂。两个理由都要求对整个第一坐标的假设。对真实的 Newton 首项，后续项仍可能在 (2696) 所取阶产生贡献，不能由本章排除。
