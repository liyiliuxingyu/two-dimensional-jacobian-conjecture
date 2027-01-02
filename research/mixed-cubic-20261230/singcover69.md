# 在奇点上改用初始面的循环覆盖

## G4195a　两个局部坐标

取 $R_i$ 的 $t=0$ 处，设 $m=m_i\ge2$。在初始乘积图将 $f_0-\alpha_i$ 乘以一个单位作局部参数 $z_0$，使 $D_0(f_0)=z_0^m$。这是在复形式级数中给非零常数项的因子取 $m$ 次根。代入
$$
                   u_0=\xi^m,\qquad S_0=\eta^m,\qquad z_0=\xi\eta .
$$
这是 $u_0 S_0=z_0^m$ 的有限覆盖。其不变量对应 $(\xi,\eta)\mapsto(\epsilon\xi,\epsilon^{-1}\eta)$，$\epsilon^m=1$，由单项式指数差即得。$R_i$ 拉回的约化曲线是 $\xi=0$，轴参数为 $t=\eta^m$。

## G4195b　外积中的幂

按 G4189，$\omega$ 是非零常数乘 $D_0(f_0)S_0^{-2}dS_0\wedge df_0$。代入上式得到
$$
                       \omega=\xi^m E(\xi,\eta)\,d\xi\wedge d\eta ,
                   \qquad E(0,0)\ne0 .
$$
确实 $D_0/S_0^2=\xi^m/\eta^m$，而 $dS_0\wedge dz_0=-m\eta^m d\xi\wedge d\eta$，$df_0/dz_0$ 为单位。由此可以对覆盖上的形式级数使用行列式方程。覆盖上的导数阶须按 $t=\eta^m$ 换回初始参数。
