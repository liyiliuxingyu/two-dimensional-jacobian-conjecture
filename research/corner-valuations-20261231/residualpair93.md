# 把没有单轴提升的行接回矩阵

## G6123a　剩余片与终层对角

在 G6112 中另选若干不同的真轴作补充行，不要求浸入或单轴提升，允许同像。第 $j$ 层每一个正幂相位都有相同数目的剩余片
$$
              L_j=M-\sum_{\lambda\text{ 所选且在 }j}
                                     (a_\lambda/t_\lambda)B_{1,\lambda}.
$$
这来自 G6114 及对所有相位的循环运输。补充行 $i$ 的标记大小 $s_i=e_i f_i\ge2$，全部在剩余片内，故 $L_j\ge s_i$。仍取 $M-s_i\ge2$。将共同 $\Lambda$ 取到所有行均满足 [G421](../packets-20261220/chart23.md) 且不同高度全分开，记
$$
   h_i=1+n_i(\Lambda-1),\quad
   A_i=(\gamma(s_i)-1)(h_i-\Delta_i/s_i)
                      +(M-1)(M-2)\Omega_i/(s_i(s_i-1))^2 .
$$
修正用 [G384](../ramification-20261220/moment22.md) 的有限处定义。

## G6123b　补充行保留一整块

设 $Q_j$ 是 $I^*-I(\Lambda)$ 在第 $j$ 层补充行上的主块。则
$$
    \operatorname{diag}(\mathcal A_\lambda,A_i)
            \succeq I^*+\bigoplus_j(\gamma(L_j)-1)Q_j .
$$
空块和所选行处都填零。确实，在 $\lambda=1$ 之后每个中心沿 G6114 的路径对全部剩余片同时置换平均，并对所选行沿用 G6116。剩余片内的任意标记平均后是同一向量，按 [G445](../layers-20261220/kernel24.md) 的内积公式，独立均匀抽取不同大小的两个子集也给 $\gamma(L_j)$。与所选行的内积为一，跨层此时已无共用长度。故由 G6117 的相减得到。$Q_j$ 是长度的 Gram 矩阵，乘数 $\gamma(L_j)-1$ 则允许为负。
