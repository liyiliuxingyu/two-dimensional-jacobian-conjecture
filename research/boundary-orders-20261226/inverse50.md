# 两个变量同时趋向边界时仍可反演

## G2134a　建立统一缩放

在 G2133 的图内记
$$
       A(\rho,v)=U,\quad B_1(\rho,v)=V,\quad D_0=pm.
$$
两者是多项式，且
$$
       A_\rho (B_1)_v-A_v (B_1)_\rho=-\epsilon a\rho^{e-1}.
$$
为避免把只对有界 $v$ 的公式用于无界 $v$，下面核对每个单项。按 $T^{-pJ_0}U$ 对 $Z$ 的有限多项式展开，得
$$
 A(\rho,v)=\sum_{j\ge0}A_j(\rho)v^j,\qquad
 A_{D_0}(0)=c,\quad
 \operatorname{ord}_\rho A_j\ge e(j-D_0)+a\quad (j>D_0).
$$
末一式因 $Z$ 次数高于 $pm$ 的项都多一个 $1/T$。小于 $D_0$ 的各项只用 $A_j$ 为多项式。

令 $U=S=c\lambda^{D_0}$，$|\lambda|$ 大，考虑
$$
    \rho\to0,\qquad \rho^e\lambda\to0,\qquad v=\lambda H .
$$
则 $A(\rho,\lambda H)/S$ 在有界 $H$ 上连同一阶导数对 $H$ 一致趋于 $H^{D_0}$。事实上这是 $\rho,\lambda^{-1},\rho^e\lambda,H$ 的多项式。对任一 $\omega^{D_0}=1$ 有唯一解 $H=\omega+o(1)$，并且它是上述前三个小变量的解析函数，记 $v=v_\omega(\rho)$。当 $\rho$ 在到零的线段上移动，三项小量的界不会变坏。

## G2134b　在固定 $U$ 上积分

在这个解上对 $\rho$ 求导，有
$$
       \left.\frac{dV}{d\rho}\right|_{U=S}
           =\frac{\epsilon a\rho^{e-1}}{A_v}
           =\frac{\epsilon a\lambda\omega}{D_0 S}
                          \rho^{e-1}(1+o(1)).
$$
故写 $V_\omega^0=B_1(0,v_\omega(0))$ 后得到
$$
       \boxed{\quad S(V-V_\omega^0)=
          \frac{\epsilon a}{eD_0}\,\omega\lambda\rho^e(1+o(1)).
                         \quad}                                \tag{2134}
$$
积分时将 $\rho$ 换成 $s\rho$，$0\le s\le1$。除掉 $\lambda\rho^e$ 后余下的函数仍在三个小变量处解析，常数项非零。这使后面可以再次用隐函数定理。
