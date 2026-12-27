# 放开两个矩的一般问题

## G1135a　定义代数集

不再要求 (1094)。固定 $n\ge3,\ m>n,\ n\nmid m$ 及
$$
              H_*(T)=\sum_{l=3-n}^m h_l T^l,\quad h_m\ne0 .
$$
仍取 $U=v^n+\sum_{i=0}^{n-2}u_i v^i$，令 $Y_*=U^{1/n}$，定义
$$
       V=[H_*(Y_*)]_{\ge0},\qquad
       M_i=[v^{-1-i}]H_*(Y_*) .
$$
考虑约化代数集
$$
       \mathcal W:\quad M_i=0\quad(0\le i<n-3),\qquad
               \sigma=M_{n-3},\quad \tau=M_{n-2}.             \tag{1135}
$$
未预设每个分量都是曲面。这里 $\sigma$ 和 $\tau$ 都是函数，没有预定其取值。

## G1135b　各个截面

因为 $U$ 中心化，$Y_*^{2-n}=v^{2-n}+O(v^{-n})$。所以 $\sigma=\sigma_0$ 的纤维就是 G1084 中 $H=H_*-\sigma_0 T^{2-n}$ 的问题，$\tau$ 及 $V$ 均不变。

在任意满足 (1135) 的一参数族中，取任一参数 $x$，直接对
$$
        H_*(Y_*)-V=\sigma v^{2-n}+\tau v^{1-n}+O(v^{-n})
$$
求外积得
$$
                     J_{x,v}(U,V)=n(\sigma_x v+\tau_x).
                                                               \tag{1135a}
$$
这里 $U_v$ 没有 $v^{n-2}$ 项，且 $\deg U_x\le n-2$，所以没有额外常数修正。固定 $\sigma$ 时，前卷的线性化、一次分量和有限逃逸定理均可用。
