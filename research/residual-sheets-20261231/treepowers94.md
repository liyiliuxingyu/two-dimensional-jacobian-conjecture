# 从叶向根合并所有相对扭转

## G6165a　逐节点的整数

记真节点 $i$ 的后续叶数为 $M_i$，直接子方向叶数 $M_{i+1}$，$M_1=t$。按 [G6068](../corner-valuations-20261231/reducedtree93.md)，有
$$
       R_i=1+D_i M_i,\quad R'_i=1+D_i M_{i+1},\quad
                H_i R'_i=H_{i+1} R_{i+1}
$$
其中最后一式用于后继仍是真节点时。$B=H_1R_1$ 与 $t$ 互素。取 $\nu$ 使 $H_1\nu\equiv1\bmod t$。由 $H_i\equiv H_{i+1}\bmod M_{i+1}$ 及各级整除，可置
$$
             z_i=(H_i\nu-1)/M_i\in\mathbb Z .
$$
若子节点仍真，直接相减得
$$
       (M_i/M_{i+1})R'_i z_i
                         =D_{i+1}-D_i+R_{i+1}z_{i+1}.
$$

## G6165b　一个节点的旋转如何限制到子盘

记相应正向盘边为 $\omega_i,\omega_c$。[G2601](../synchronized-blocks-20261227/restriction54.md) 给 $\omega_i^{R_i}$ 在子支撑上等于 $\omega_c^{(M_i/M_{i+1})R'_i}$。其方向来自同一外部循环图。绕外盘 $R_i$ 周，在多项式投影大圆上绕一周，全部子方向的线性因子乘积绕 $M_i/M_{i+1}$ 周。绕子盘 $R'_i$ 周，只绕相应单因子一周。

此处先在原层取环路，再经实际部分的等纤维映射投到下层。每个子支撑都是完整纤维的并，见 [G6040](../critical-products-20261231/saturatedtree92.md)。$D_i,M_i,R_i,R'_i$ 均不改，故置换等式保留。无须从同一阶的两个循环子群猜测生成元相同。
