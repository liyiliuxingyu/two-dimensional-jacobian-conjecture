# 每组均值消去一次误差

## G7019a　改用真正的均值

固定一般 $P=u_0$。给 G7018 的每组非中心根取算术均值 $b_i$，$1\le i\le2e$，在同一 Puiseux 域内计算。写各根为 $b_i+\epsilon_{i\ell}$，则
$$
       b_i=O(w),\qquad \sum_{\ell=1}^p\epsilon_{i\ell}=0,
             \qquad\epsilon_{i\ell}=O(w^{-e-2}).
$$
这些均值未必是多项式。对 $1\le j\le2e$，二项式展开给
$$
      \frac1p\sum_\ell (b_i+\epsilon_{i\ell})^j
                     =b_i^j+O(w^{j-2e-6}).
$$
一次误差严格为零，二次误差的最高指数为 $j-2-2(e+2)$，更高次还要小。此步是将半径从逐根的一次精度提升为乘积所需精度的关键。

## G7019b　中心组的相位

令 $\sigma_j$ 是全部根的 $j$ 次幂和除以 $p$。因 $P$ 关于 $z$ 的最高系数是非零常数，$\sigma_j\in\mathbb C[w]$。中心组在 $e$ 阶旋转下封闭，故其对 $\sigma_j$ 的贡献在 $e\nmid j$ 时为零，在 $j=e,2e$ 时为 $O(w^{-j\lambda})$。由 $e\lambda>e+4$ 得
$$
           \sigma_j=\sum_{i=1}^{2e} b_i^j+O(w^{j-B}),
                           \quad 1\le j\le 2e .
$$
误差统一到 $B=2e+4$，剩余两阶裕量不必用尽。按根直接代入代表中心则不能保证这样的精度。
