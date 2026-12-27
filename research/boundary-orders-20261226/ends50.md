# 参数无穷处的一张分配表

## G2122a　同时计算所有极限和总次数

把 $DH$ 按 $X_0$ 齐次化到 $M$ 次，代入 $\gamma(t)$ 后按 $t$ 取最高系数。由 G2120，所得二元齐次式是
$$
         \mathcal L_\Gamma=\operatorname{hom}_M(D L_\Gamma).
                                                               \tag{2122}
$$
$\operatorname{hom}_M$ 表示总次数补至 $M$。在 $t=\infty$ 处，取各普通分量 $C$ 的光滑完备模型。每个点 $Q$ 给出一个 $x(Q)\in\mathbb P^1$，重数 $m_Q=-\operatorname{ord}_Q t$。若有轴 $D_i$ 映到 $\Gamma$，还须给该轴的常数 $x$ 值加上 $e_i f_i$。这正是 $\mathcal L_\Gamma$ 的全部根和重数。

由 G2121，一般 $t$ 上的普通点贡献一次，每个轴上一般点贡献 $e_i$ 次。用 $1/t$ 的分数幂同时展开所有这些 $x$，一个极点 $Q$ 给出 $m_Q$ 个共轭。每个线性因子先除去其两个系数的公因子幂，使约化后非零。因乘积的约化非零，得到的正是最高系数，故成立。不需要 $(x,t)$ 区分同一底点上的所有解。

## G2122b　还可计算趋于无穷的阶数

所求 $\xi=\sum_C\xi_C$ 由 (2118a) 及 [G1969](../slice-differences-20261226/companion48.md) 给出
$$
 \boxed{\quad \xi=n_\Gamma-\sum_{i\in I}r_i
     \begin{cases}
        f_i I(\Gamma_i,\Gamma),&\Gamma_i\ne\Gamma,\\
        f_i(2\delta_\Gamma-1)+1/j_i,&\Gamma_i=\Gamma .
     \end{cases}\quad}                                        \tag{2122a}
$$
$I$ 在此式右侧表示两条像在仿射目标中的总交数，$\delta_\Gamma$ 是全部有限点的正规化余长。$\xi$ 按 $x$ 的极阶计算。(2122) 在无穷值的根重数扣去同像轴后则按 $t$ 的极阶计算。二者同时为零或同时为正，数值未必相等。
