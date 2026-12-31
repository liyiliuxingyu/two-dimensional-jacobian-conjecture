# 目标偏移的一阶系数

## G6222a　较早切口只给低阶误差

仍用 G6221 记号。记进入本段的指数为 $\nu_0$，根段用 $\nu_0=1/B$。沿任一首根取相容的细中心 $D_\zeta$，只含严格高于 $1/B$ 的幂。在前一节点的出圈上有
$$
                 \Omega=D_\zeta+O(|T|^{\nu_0})
$$
见 [G3015](../local-fibres-20261227/carry56.md)。最初一段在固定底圆用 [G2905](../local-fibres-20261227/finevalues56.md)。选 $\nu_0<\theta'<\theta$，并使 $[\theta',\theta]$ 不含支撑。由 $U$ 固定时的恒等式
$$
       r\frac{d\Omega}{dr}=-\frac{\kappa U}{U_w}
$$
沿径线积分到 $|r|=|T|^{-\chi_E(\theta')}$，得 $\Omega-D_\zeta=O(|T|^{\theta'})$。确实 [G3010](../local-fibres-20261227/interval56.md) 的两端估计给导数模上界为常数乘 $(|T|\,|r|^{-d})^{1/m}$，对 $d\log|r|$ 的积分至多为末值乘 $m/d$。

## G6222b　取得首项常数

在余下的紧指数区间，G6221 给
$$
    r\,d\Omega/dr=-\frac{\kappa}{pm}w_0(1+o(1)),\qquad
                 r\,dw_0/dr=-\frac d m w_0 .
$$
积分误差为 $o(|T|^\theta)$，仍用同一上界。以 $D_{>\theta}$ 记 $D_\zeta$ 严格高于 $\theta$ 的部分，删去的有限项也为低阶。于是在整个领圈有
$$
       \boxed{\quad \Omega-D_{>\theta}
                      =\frac{\kappa}{p d} w_0+o(|T|^\theta) .\quad}
$$
截断唯一，且在每条领圈上不变，因为不同截断的距离除以 $|T|^\theta$ 趋于无穷。
