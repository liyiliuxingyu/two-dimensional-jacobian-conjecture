# 不必先求奇重原点的接触阶

## G3891a　以图内的第四个函数作参数

从 [G3883](../double-model-20261230/snormal65.md) 的环
$$
    {\cal R}=\mathbb C[W,WQ,f,S_1],\qquad S_1=QD(f),
             \qquad D(T)=\prod_c(T-c)^{l_c}
$$
出发。下标 $c$ 现在指 $f$ 的值。$\beta\ne0$ 时称混合型。此时 $W=0$ 除了 $E_c$ 还有平面图的线 $E'$，$Q$ 为其坐标，$k'=1$。$\beta=0$ 时称奇重型，合并 $c=0$ 为星号线，令 $l_*=0$ 若 $D(0)\ne0$。所有 $E_c$ 以 $S_1$ 为坐标。它们是互不相交的仿射直线。

在 $S_1\ne0$ 处置 $u=D(f)/S_1$，则
$$
 Q=1/u,\quad W=fu^2+\beta u,\quad
               dW\wedge dQ=-D(f)S_1^{-2}\,dS_1\wedge df .
$$
所以 $k_c=\operatorname{ord}_{E_c} W$ 在混合型为 $l_c$，在奇重型为 $2l_c+\mathbf1_{c=0}$。星号线即使 $l_*=0$ 也由此图覆盖一般点。在 $E'$ 上外积无零极。

## G3891b　体积因子的完整除子

令 $J=V_W U_Q-V_Q U_W$，则 $\omega=J\,dW\wedge dQ$。由 [G3877](../double-model-20261230/uniformaxes65.md)，每根真轴上的 $W$ 都非常值。于是
$$
   \operatorname{div}(J)=\sum_i\lambda_i D_i-\sum_c l_c E_c .
                                                               \tag{3891}
$$
因此 $T=1/J$ 在 $X$ 上正则。这里只计算在素曲线一般点的阶，不需先知道奇重商点上轴的切线。
