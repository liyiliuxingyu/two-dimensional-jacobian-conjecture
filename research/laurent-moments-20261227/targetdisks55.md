# 同时截取所有终式图的目标圆盘

## G2876a　统一的门槛

在 G2875 的图类中取
$$
       \beta_0=\max_{\text{图}}\tau(r_1)<S_* .
$$
固定有理数 $\beta_0<\beta<S_*$，避开所有非零 $c_\rho$ 的下标，令
$$
       d=\operatorname{lcm}\{\operatorname{den}\rho:
                               \rho>\beta,\ c_\rho\ne0\}.
$$
每一图都有 $d\mid d_*$，故 $d\mid L,m,\ell$。在本节 $d$ 为这一个公共整数。固定一般的大 $U=T^p$，取 $\Omega=UV$ 为目标纤维坐标。圆盘中心为下列数的不同取值，
$$
           C_\zeta=\sum_{\rho>\beta}
                           c_\rho \zeta^{B\rho} T^\rho,\qquad \zeta^n=1 .
$$
因为包含 $S_*$，保持全列的相位有 $B/d$ 个，故有 $pd$ 个不同中心。圆盘半径先取 $|T|^\beta$。各中心的差具有严格更高的阶，故这些闭盘两两不交。$T$ 的开根分支改变只重新编号。

## G2876b　每张图使用的尺度

在一张图选唯一的 $\delta$ 使
$$
          0<\delta<\lambda,\qquad
             \beta=\frac{E+\delta}{L+m\delta},\qquad
                    a_1=\frac1{L+m\delta}.
$$
由 G2868b，对于 $\mathcal T=UV-\sum_{\rho>\beta} c_\rho^* U^{\rho/p}$，在 $s=|T|^{a_1}u,\ w=|T|^{a_1\delta}v$ 且 $u,v$ 分别在任一固定紧环域内时，
$$
      \frac{U}{|T|^p}=u^P v^N+o(1),\qquad
      \frac{\mathcal T}{|T|^\beta}=A_0 u^E v+o(1).             \tag{2876}
$$
首式为单项式，故开根统一按 G2865 选取。两处误差对环域及 $T$ 辐角一致。
