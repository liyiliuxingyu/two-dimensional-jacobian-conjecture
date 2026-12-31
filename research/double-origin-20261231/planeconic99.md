# 二次曲线模型的反向平面映射

## G6559a　先作最小允许的二次重复

取任意 $\lambda\in\mathbb C$，独立自变量 $X,Y$。在 $X\ne0$ 令
$$
   w=\lambda+2X^{-2},\qquad z=X+X^3Y,\qquad
   D=z^2,\qquad T=z(1-Dw),\qquad u=w(2-Dw).
$$
则 $T^2=D(1-Du)$。$D w=(1+X^2 Y)^2(2+\lambda X^2)$，所以 $Dw$ 为多项式且 $2-Dw$ 被 $X^2$ 整除。故 $D,T,u$ 同时在整张平面多项式，给态射 $\varphi_\lambda:\mathbb A^2\to S^-$。

在 $X=0$，有 $D=T=0$，$u=-2\lambda-8Y$。整条原线以一次参数扫过重纤维的约化直线，不能把 $w$ 的负幂误读成 $\varphi_\lambda$ 的极点。

## G6559b　行列式和域次数

由 G6538b 换 $w=1/t$，
$$
       \varphi_\lambda^*\frac{du\wedge dD}{T}
             =4\,dw\wedge dz=-16\,dX\wedge dY .
$$
所以该映射处处局部同构，特别包括中心线。因 $z$ 对 $Y$ 是一次且 $w$ 对 $X$ 次数二，G6544a 同样适用，给 $[\mathbb C(X,Y):\mathbb C(S^-)]=4$。

单独的 $\varphi_\lambda$ 以 $S^-$ 为目标。须额外给定 G6558 第三项才得到通常平面到平面的 Keller 多项式。
