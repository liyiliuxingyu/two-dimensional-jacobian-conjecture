# 一次开根同时消去两个系数

## G3898a　把最高次系数化成常数

取 $A^m=W,\ Y=A^a Q$。上方的有理函数仍写 $x$，外积系数记 $\mathcal J$。由于 $m=2a+1$，
$$
 \begin{aligned}
   x&=C\frac{\prod_{\mathcal Z}(Y-Y_\alpha)}
                   {\prod_{\mathcal P}(Y-Y_\alpha)},\\
   \omega&=\mathcal J\,dA\wedge dY,\qquad
   \mathcal J=m A^a J=C''\prod_{\mathcal D}(Y-Y_\alpha),\\
   f&=A Y^2-\beta A^{-a}Y,\qquad S_1=A^{-a}Y D(f).
 \end{aligned}                                                \tag{3898}
$$
第一式中 $mL$ 个根的差额抵消 $W^{-aL}$，第二式中 $mae-aN=-a$。这只是放大函数域来计算，局部幂零性只在原来的 $W,f,S_1$ 上使用。

## G3898b　必须有增长的根

在 $A=\infty$ 取 Puiseux 最高指数，零函数取负无穷。令 $r$ 为 $\mathcal P\cup\mathcal Z$ 中 $Y_\alpha$ 的最大指数。若所有这些根有界，则对任意固定 $c\ne0$，$x=c$ 的首一方程也只有有界根，因为分子次数严格更小。于是沿一般 $t$ 纤维的 $y\to\infty$，$Y$ 有界。由 (3898)，$f=O(A)$ 且 $S_1$ 有界。它是该仿射直线上的多项式，故为常数。

这将给 $S_1\in\mathbb C(t)$。但 $t$ 在 $Z$ 上取遍射影直线，$S_1$ 正则，故它只能是复常数，与定义矛盾。因此 $r>0$。
