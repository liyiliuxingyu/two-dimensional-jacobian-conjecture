# 一个精确的形式逆支

## G2263a　由有限精度转为独立的辅助函数

在 $\mathbb C(T)[[1/w]]$ 中，由 $\mathcal I_T$ 的常数层可逆，有唯一解
$$
      \mathcal I(T^\sharp,w)=\mathcal I(T,w),\qquad
                  T^\sharp=a_0 T+O(w^{-1}) .
$$
其中 $a_0^K=1$。G2262 只允许将此辅助解的前 $B$ 层用于真实换元。为简化书写，令
$$
       \Phi(T)=\sum_{j=1}^N\phi_j T^j,\qquad
                             T^\sharp=a_0 T(1+U).
$$
展开原函数有
$$
  \mathcal I(T,w)=
      \sum_{h=0}^n \binom nh w^{-h}
          \sum_{j_1,\ldots,j_h}
            \frac{\phi_{j_1}\cdots\phi_{j_h}
                           T^{-K+j_1+\cdots+j_h}}{K-j_1-\cdots-j_h}.
                                                               \tag{2263}
$$
空组给 $T^{-K}/K$。因 $Nh\le Nn=K-1$，所有分母均为正整数，不产生对数项。

## G2263b　两个分次

乘上 $T^K$ 后，用独立变量 $b_j=\phi_j T^j/w$ 看待方程。其关于 $U$ 的常数层导数为负一。故 $U$ 是 $b_j$ 的无常数项幂级数，每个 $w^{-h}$ 项恰来自总次数 $h$。当所有 $s\nmid j$ 的 $b_j$ 置零，$U=0$ 直接满足方程。由唯一性，$U$ 的每个非零单项都至少使用一个 $s\nmid j$ 的变量。

记 $j_0=\operatorname{ord}_0\Phi$。由 G2261 和 G2067a，
$$
                     1\le j_0<m\le k,\qquad s\mid j_0 .
$$
因此在总次数 $h$ 的项中，$T$ 的最低可能指数为 $k+(h-1)j_0$，只可能由一项 $\phi_k$ 与 $h-1$ 项 $\phi_{j_0}$ 达到。
