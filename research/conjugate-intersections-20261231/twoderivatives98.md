# 一次项对短边平移恰为二次

## G6510a　固定首根求两次偏导

记 $\Omega=PQ$，两次都固定 $Y_0$。由 $dP\wedge dQ=J\,dv\wedge dz$，先固定 $\lambda$ 使用 $6t\,dt\wedge dw$，再固定 $t$ 使用 $3(w^2-t)\,d\lambda\wedge dw$，得
$$
 \begin{aligned}
 \partial_t\Omega&=-\frac{6Jt}{N}Y_0\,\partial_{Y_0}w,\\
 \partial_\lambda\Omega&=-\frac JN Y_0\,
                                   \partial_{Y_0}(w^3-3tw).
 \end{aligned}
$$
符号来自把 $dY_0$ 放到第二位置。这里的 $\lambda$ 是 $v$ 的平移量，未随 $t$ 变化。

## G6510b　两个方向的系数吻合

由 G6509，$[Y_0]\,(w^3-3tw)=3\kappa^2 c_{-1}-3t\kappa$。故
$$
 \begin{aligned}
     \partial_t F_1&=-6J\kappa t/N,\\
     \partial_\lambda F_1&=3J\kappa(m\lambda+\alpha)/N^2 .
 \end{aligned}
$$
积分得
$$
 F_1(t,\lambda)=f(\lambda)-\frac{3J\kappa}{N}t^2,\qquad
 f(\lambda)=f(0)+\frac{3J\kappa}{N^2}
                          \left(\frac m2\lambda^2+\alpha\lambda\right).
$$
其中 $m>0$，所以 $f$ 一定是二次多项式。
