# 回到两图首式的分圆障碍

## G2698a　适用范围

本节与上文的实际盘覆盖平行，使用 [G2527–2536](../affine-sections-20261227/negative53.md) 的两图首式。对任意互异奇素数 $P,Q$，置 $K=P^2 Q$。以下证明 [G2533](../affine-sections-20261227/basis53.md) 的矩阵总可逆，证明含明列的有限计算。先不要求 $Q<P^2$。

对 $j\bmod P$，有唯一 $0<k_j<K$ 满足
$$
           P\mid k_j,\qquad k_j/P\equiv j\bmod P,\qquad
                         k_j\equiv1\bmod Q .
$$
记
$$
    u_j=k_j/P,\quad v_j=(K+1-k_j)/Q,\quad
    D_j=\frac1{Pu_j}+\frac1{Qv_j},\qquad
               M_{z,e}=D_{ze^{-1}}-D_0 .
$$
行列下标取 $\mathbb F_P^\times$。$u_j$ 是 $1,\ldots,PQ-1$ 中模 $Q$ 同余于 $P^{-1}$ 的全部数，$v_j$ 是 $1,\ldots,P^2-1$ 中模 $P$ 同余于 $Q^{-1}$ 的全部数。后一断言还用到 $k_j>1$。各是长 $P$ 的等差数列，排列次序可不同。

## G2698b　排除平凡特征

所有行的和非零，由 [G2532a](../affine-sections-20261227/denominator53.md) 的 $P$ 进阶比较。$P=3$ 时余下一个方向由 G2533b 直接排除。以下令 $P\ge5$，反设矩阵奇异。取模 $P$ 的原根 $c$。由 [G2534](../affine-sections-20261227/circulant53.md)，存在 $(P-1)$ 次单位根 $\omega\ne1$ 使
$$
                      \sum_{i=0}^{P-2} D_{c^i}\omega^i=0 .
$$
共轭关系将 $\omega$ 换成 $\omega^{-1}$ 仍成立。以下求和与乘积均只用 $j\ne0$。
