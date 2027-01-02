# 从第三张图回到第二张图的逐阶条件

## G7478a　按平移后的参数展开

设 $H\in\mathbb C[P,t_0]$。令
$$
       p_*(t_0)=B_*/t_0+A_*/t_0^2+1/t_0^3 .
$$
由 [G7471](inverseratio110.md)，$P=p_*(t_0)-cz/t_0^3$。在 $P=p_*$ 处作有限 Taylor 展开，
$$
       H=\sum_{i\ge0}\frac{(-cz)^i}{i!}\,t_0^{-3i}
                          \,(\partial_P^i H)(p_*,t_0) .
$$
右侧每个系数都是 $t_0$ 的 Laurent 多项式。由于 $q=1/t_0$，此式属于 $\mathbb C[z,q]$ 当且仅当
$$
        \deg_{t_0}(\partial_P^i H)(p_*,t_0)\le 3i
                    \quad\text{对所有 }i\ge0 .
$$
这里次数为最高有符号指数，零式自动满足。只需检查 $i\le\deg_P H$。

## G7478b　最高次系数的强制零点

若 $\deg_{t_0}H=m$，写 $H=H_m(P)t_0^m+\cdots$。因 $p_*=O(t_0^{-1})$，上式导数在 $t_0^m$ 的系数为 $H_m^{(i)}(0)$。所以对 $3i<m$ 必有 $H_m^{(i)}(0)=0$，即
$$
                       P^{\lceil m/3\rceil}\mid H_m(P).
$$
对 [G7474](ddegree110.md) 的两个目标，这给 $P^k$ 与 $P^{k-1}$，均恰好取等。不能将这个整除直接逐列用于未经调整的所有低次系数。
