# 按最近圆盘给任意根分配贡献

## G7071a　一个根的全部距离

固定非零 $P\in\mathbb C(x)[y]$，纵次 $D_0$，首系数为 $b$。在局部分裂域取任一根 $\alpha$，置
$$
                l_i=\max\{\rho_i,\nu(b_i-\alpha)\}.
$$
取 $j$ 使 $l_j$ 最小。由强三角不等式和 $d_{ij}>\max(\rho_i,\rho_j)$，有
$$
                       l_i=\max(l_j,d_{ij}) .
$$
确实 $l_i\ge l_j$，且 $d_{ij}\le\max(l_i,l_j)$，反向由 $b_i-\alpha=(b_i-b_j)+(b_j-\alpha)$。当 $\alpha=b_i$ 时取差的极阶为负无穷，公式仍成立。

## G7071b　带有严格余量的局部下界

由 G7070，每个根满足
$$
              \sum_i\pi_i l_i
                      =\eta+\sum_i\pi_i(l_j-d_{ij})_+\ge\eta .
$$
各根按重数求和，用自由 $Y$ 代入线性因子，得
$$
             \sum_i\pi_i\nu_i(P)
                           \ge\nu(b)+D_0\eta .
$$
等号当且仅当每个根都在某个给定圆盘内。因为若该根不在任何圆盘中，$l_j>\rho_j$，而 $\pi_j>0$。这条不等式没有预设 $P$ 属于某个全局空间，也没有假设根的中心有界。
