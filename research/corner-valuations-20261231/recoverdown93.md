# 只从下层横截指数和共轭恢复整条路径

## G6069a　由叶向上算

固定 G6066 的一个相位。由 [G2296](../mixed-traces-20261227/recover51.md)、[G6043](../critical-products-20261231/cosetbalance92.md)，一个盘部分中的 $t$ 个高度相对于固定高度由 $\mu_t\subseteq\mu_a$ 给出。只比较这 $t$ 个旋转。$z^{-m}$ 的系数乘 $\epsilon^{-m}$，故第一次使当前稳定子缩小的下标依次是 $D_i$，新大小是 $M_{i+1}$。这可直接用 [G2295](../mixed-traces-20261227/regularpolygon51.md) 的 $V$ 差阶 $1+D_i/(pd)$ 核对。

于是从 $B_{r+1}=E$ 逆向依次作
$$
   H_i=\frac{B_{i+1}}{1+D_iM_{i+1}},\qquad
   u_i=D_iH_i,\qquad B_i=H_i(1+D_iM_i).
$$
每一步必须整除，且得到的 $u_i$ 和 $H_i$ 必须满足 G6068。不必猜上层盘的次数。

## G6069b　下层的循环与亏格

由 [G6040](../critical-products-20261231/saturatedtree92.md)，沿同一路径的各子盘边界在下层活动片上是 $B_i$ 轮换。$B_i$ 也满足 $\gcd(B_i,M_i)=1$，因为上层对应长度与 $M_i$ 互素。沿各 $M_i-M_{i+1}$ 个离开的方向计数，或逐式相减，得
$$
          B_1=E+\sum_i (M_i-M_{i+1})u_i,\qquad
                  2\gamma_0=1-B_1+t(E-1).
$$
第二式核对 [G6039](../critical-products-20261231/entirequot92.md)。$B_1$ 之外还要计同正幂部分的另外 $a/t-1$ 个盘部分。只将一个盘全体片数除以 $\kappa$ 一次。
