# 把临界环整除改写为简单极点

## G5976a　保留非线性底参数

现在按 G5968b 回到一般近似根
$$
        K(x,z)=z^q-Q(x)+\sum_{j=1}^{q-2}c_j(x)z^j ,
              \qquad \deg c_j+jm/q<m .
$$
令 $Q$ 首一 $m$ 次且无次首项。沿用 [G5961](../triangle-families-20261231/previousbasis91.md)，$X=R(t),\ K(X,Y)=S(t)$，$e\mid d$ 且 $2e\le d$，$\mathbb C[R,S]=\mathbb C[t]$。在下文 $t$ 同时用作多项式环的独立变量，代回参数时写作 $t(u)$。置
$$
 \begin{aligned}
       \mathcal B &= \mathbb C[s,x,z]/(K_z,K-s),\\
       \mathcal B_S &= \mathcal B\otimes_{\mathbb C[s]}\mathbb C[t],
                                     \quad s\longmapsto S(t),\\
       U&=-K_x,\qquad
       \Phi=\frac{(R'U+S')^2}{R-x}.
 \end{aligned}
$$
撇号在 $R,S$ 上均为对 $t$ 求导。

## G5976b　只数真正的极点

由 [G5964](../triangle-families-20261231/tiltweight91.md)，$\mathcal B$ 对 $\mathbb C[s]$ 自由，基为 $x^i z^j,\ 0\le i<m,\ 0\le j<q-1$。张到 $\mathbb C(t)$ 后 $R-x$ 可逆，因为再商它即得到 $K(R,z)-S$ 与其 $z$ 导数的商环，最小方程可分。故 $\Phi$ 有唯一的有理函数坐标。

由 [G5961](../triangle-families-20261231/previousbasis91.md)，$t(u)$ 的不同有限临界值所给一次因子的乘积消去 $\Phi$ 的所有有限极点。它们至多全为简单极点。实际出现的极点集记为 $P$，$k=|P|$，则 $k\le q-1$。
