# 全部活动分量共有的度数和亏格

## G2885a　先在一个盘中平均

按终式图下标 $t$ 写 $\ell_t$ 和 $h_t=\gcd(\ell_t,m_t)$，另记
$$
       K_*=\sum_t\ell_t,\quad H_*=\sum_t h_t,\qquad
       \mathcal H=\sum_i(e_i-1)d_i k_i^* .
$$
最后一个和遍历全部轴。设每盘有 $b$ 个活动分量，令 $D_*=bd$。由 G2884 和 G2882，每个分量从第 $t$ 图取得 $\ell_t/D_*$ 张，组成 $h_t/D_*$ 条边界圈。每个分量还在每条轴上有 $d_i k_i^*/D_*$ 个点。确实标记点全在活动分量中，且运输保持轴而传递置换活动分量。故
$$
         D_*\mid h_t \quad(\text{每个 }t),\qquad
         D_*\mid d_i k_i^* \quad(\text{每个 }i).
                                                               \tag{2885}
$$
这里不把不同轴映到同一像的情况视为一条轴。另由 $h_t\mid m_t$，$D_*$ 也整除每个 $m_t$。

## G2885b　一条统一的 Euler 等式

所有活动分量同胚，记亏格为 $\mathfrak g$。每个分量到闭盘次数为 $K_*/D_*$，分歧总阶为 $\mathcal H/D_*$。由带边界的 Riemann–Hurwitz，或取含全部分歧值为顶点的三角剖分后逐个单形计数，
$$
          2-2\mathfrak g-\frac{H_*}{D_*}
                        =\frac{K_*-\mathcal H}{D_*}.
$$
因此
$$
       \boxed{\quad \mathcal H=K_*+H_*+2D_*(\mathfrak g-1).\quad}
                                                               \tag{2885a}
$$
该式适用于任意多个终式图、任意多个轴和任意横截指数。$H_*$ 计算的是边界圈数的整数倍，不能直接换成终式图数。
