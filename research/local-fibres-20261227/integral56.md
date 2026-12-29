# 积分一次即可控制全部低项

## G2915a　固定目标第一坐标

保留 G2914 的解标号。由 $U_y=(pB)u/y\,(1+O(\epsilon(X)))$，
$$
       \frac{d\Omega}{dX}=-\frac{u}{U_y}
               =-\frac{\zeta Y}{pB\lambda}(1+O(\epsilon(X))).
$$
而 $f=-R_0/(pB\lambda)$ 满足 $f'=-1/(pB\lambda)$。在固定的 $|X|=r$ 用 G2905a 作积分常数，沿每条径线向内积分。得到
$$
             \Omega-D_\zeta=Y\zeta f(X)
                      + O(|X|^{1-A_c/B-\Lambda}) .             \tag{2915}
$$
这里 $f(X)$ 省略底值 $c$。误差由积分 $\int_{|X|}^r t^{-A_c/B-\Lambda}dt$ 控制，因 $A_c/B>1$，不出现对数，固定 $O(1)$ 误差也可吸收。估计对辐角一致。相对首项的误差为 $O(\epsilon(X))$。同样，由导数式，
$$
       X\frac{(\Omega-D_\zeta)'}{\Omega-D_\zeta}
                  =1-A_c/B+O(|X|)+O(\epsilon(X)).
$$
这一步只对有限多项式 $U$ 作一致估计，没有将固定底的无穷级数逐项移至移动圈。

## G2915b　取到任一中间尺度

在 $|X|=|Y|^{-\kappa}$，取 $0<\kappa<1/\Lambda$，则
$$
                |\Omega-D_\zeta|\asymp |Y|^{1+\kappa\Delta_c^+/B}.
$$
严格中间指数恰为 $1<\sigma<l$，因为
$$
           1+\Delta_c^+/(B\Lambda)=1+K\Delta_c^+/W=l.
$$
统一把 G2876 的粗截断高度 $\beta$ 选得高于每个第一边的 $\nu_1$。此附加选择总可以实现。只要外圈未到 $l$，它到细中心的距离就是粗半径的小量。
