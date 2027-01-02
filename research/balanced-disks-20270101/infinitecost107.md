# 无穷底值可以不借助首系数方程

## G7234a　对每个新盘单独取最低尺度

在无穷处写 $a_*=\deg a_0=A/g_0$。G7168 给
$$
              -a_*=\sum_j N_j d'_{ij}\ge m_0\theta_i ,
$$
因为每个非对角距离都严格大于 $\theta_i$。由 $\varepsilon_\infty=-1$，
$$
       H'_\infty=\sum_O \big(rN(-1-\theta_O)-N/l\big)
                                       \ge a_*-2m_0 .
$$
等号要求仅有一个中心且 $r=l=1$。反向这三个条件也足够，因为此时 $\theta=-a_*/m_0$。这一估计允许 $a(x)$ 只有一个根，未用 [G246](../rulings-20261219/norm18.md) 对非一次辅助方程的要求。

## G7234b　实际局部贡献求和

记 $L_\infty=H'_\infty-a_*+2m_0\ge0$，有限处用 G7232 的 $L_c$。由 $\sum_{c\ne\infty}\alpha_c=a_*$，
$$
                    2\delta-2=\sum_{c\in\mathbb P^1}L_c-2m_0 .
$$
若 G7231 的三根边界成立，则 $m_0=3$，其中至少一个高重根。由 G7233，三个有限根合计至少 $4+2+2=8$，于是 $2\delta-2\ge2$，与 $\delta=1$ 矛盾。

所以 $R\ge3$ 时 $\delta\ge2$，亦即 $H\ge J+G_*+2g_0$。这里消除了 G7224 和 G7231 留下的全部三根、四根且差一的边界。
