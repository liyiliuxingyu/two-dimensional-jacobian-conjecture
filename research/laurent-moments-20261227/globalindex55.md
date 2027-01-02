# 直接确定活动分量的数目

## G2886a　所需的最大公因数

将 G2885 的 $h_t$ 与轴上的 $h_i$ 区分，轴上始终用 $d_i k_i^*$。定义
$$
             D_0=\gcd\big(\{m_t\}_t,\{d_i k_i^*\}_i\big).
$$
则
$$
                       \boxed{\quad D_*=D_0 .\quad}            \tag{2886}
$$
一侧 $D_*\mid D_0$ 已由 G2885 得出。另一侧将推广 [G442](../layers-20261220/components24.md) 的乘积开根法。该处只在 $x$ 极端开根，本次还要避开每一个有限高重根处的终式图，并向全部有限轴延拓。

## G2886b　首系数与特殊直线的整除

先有 $D_0\mid B$，由 $B=\sum_{i\in I_\infty}r_i d_i k_i^*$。对首系数 $P(x)=[y^{pB}]U$ 的一个根 $c$，令 $A_c$ 为重数除以 $p$，$B_c=\deg_y U(c,y)/p$。设 $r_i$ 为轴上 $x-c$ 的零阶，$s_i$ 为 $y$ 的极阶。对中心在 $c$ 的图，用 $A'_t$ 表示 G2873 的开根指数，$b_t$ 为 $P_*$ 的最高次数。按 G2834 有 $b_t>A'_t+E_t$，所以 $g_t\mid b_t$。固定一般 $U$ 后按根数与极阶分开求和，
$$
 \begin{aligned}
 B&=B_c+\sum_{i\in J_c} r_i d_i k_i^*
                    +\sum_{t\to c}(A'_t/g_t)m_t,\\
 A_c&=\sum_{i\in J_c}s_i d_i k_i^*
                    +\sum_{t\to c}(b_t/g_t)m_t .              \tag{2886a}
 \end{aligned}
$$
第二式用一般 $U$ 时有限根非零，所有根的乘积极阶为 $pA_c$。故 $D_0$ 整除 $B_c,A_c$，特别 $P$ 有多项式 $pD_0$ 次根。
