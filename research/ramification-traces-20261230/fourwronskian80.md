# 同时控制所有高重驻点

## G5052a　目标估计

记 $p_0=\operatorname{ord}_{w=0}B\ge1$，$k_t=m_t-1$ 如 G5047，$x_+=\max(x,0)$。下面证明
$$
                   \sum_t(k_t-3)_+\le4q+1-p_0\le4q .
$$
本组只用第一坐标
$$
        f(t)=G(w)+4(1-ct^2)-4t(1-ct^2) B(w),\qquad w=t^2-ct^4
$$
的结构及 $G'(0)=-4c$。后一个等式由 [G4957](../shift-relations-20261230/centerreview79.md) 的 $p(0)=-4,\ p(0)F'(0)=16c$ 及 $G=F+wB^2$ 得到。在任何 $t_0$ 都有
$$
              \operatorname{ord}_{t_0}(f-f(t_0))\ge k_{t_0}+1.
$$

## G5052b　用四个共轭作列

在 $w$ 上取 $t$ 的四个局部共轭 $t_i$，置 $f_i=f(t_i)$。构造
$$
         \Omega=\det\left(\frac{d^a f_i}{dw^a}\right)_{1\le a,i\le4}.
$$
这是四个导数的朗斯基行列式。共轭的置换至多改变其符号，故 $\Omega^2$ 为 $w$ 的有理函数。本文对 $\Omega$ 的每个阶取平方对应阶的一半。有限处只有 $0$ 和 $w_*=1/(4c)$ 可能出现极点，因为 $dw/dt=2t(1-2ct^2)$。取导数一至四而不取零阶，使各个 $f(t_0)$ 的常数值不参与估计。
