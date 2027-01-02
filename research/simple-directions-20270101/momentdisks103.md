# 由部分幂和恢复所有方向

## G6860a　精度假设

设 $P\in\mathbb C[w,z]$ 关于 $z$ 的次数为 $pB$ 且首项系数为非零常数，其中 $p$ 为正整数。固定一般 $u$，在 $w$ 无穷的 Puiseux 域内设有 $n$ 个不同中心
$$
                b_i=\gamma_i w+o(w),\qquad
                   \gamma_i\ne0,\quad \gamma_i\ne\gamma_j
                                    \ \ (i\ne j).
$$
每个中心附近有 $p$ 条 $P=u$ 的根，均为 $b_i+O(w^{1-B})$。把其余 $pd$ 条根记为 $\rho_\nu$，假设
$$
             \sum_\nu\rho_\nu^j=O(w^{j-B}),\qquad
                            1\le j\le n .
$$
不要求不同中心的低次修正有任何比例关系。这里 $O(w^a)$ 按最高指数理解。

## G6860b　精确构造

令 $s_j$ 是全部根的 $j$ 次幂和除以 $p$。由首项系数条件，$s_j\in\mathbb C[w]$。由上节，
$$
             s_j=\sum_{i=1}^n b_i^j+O(w^{j-B}).
$$
因为每条近根与中心的幂差为 $O(w^{j-1+1-B})$。故 $\deg_w s_j\le j$。递推定义
$$
              f_0=1,\qquad h f_h=-\sum_{j=1}^h s_j f_{h-j},
                      \qquad 1\le h\le n .
$$
不把每条根先取 $p$ 次根，只将幂和除以 $p$。下一章证明这些多项式恢复中心乘积所需的精度。
