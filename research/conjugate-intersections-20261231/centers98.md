# 中间域的平均向量与正交投影

## G6454a　把次数除以上方次数

对 $K\subseteq F\subseteq L$，定义
$$
 \rho_F=r_F/k_F,\qquad
 z_F=\frac1{k_F}\sum_{i\in B_F}z_i,\qquad
 P_F=\frac1{|H_F|}\sum_{g\in H_F}g .
$$
这里 $P_F$ 是 G6453 的欧氏空间上到 $H_F$ 不动向量的正交投影。群平均自伴且幂等，像正是该不动空间。因 $B_F$ 为 $o$ 的轨道，$z_F=P_F z_o$。

用 G6451 对块内所有行相加，
$$
     \|z_F\|^2=\langle z_o,z_F\rangle=\rho_K-\rho_F,\qquad
     \|z_o-z_F\|^2=\rho_F .
$$
这个定义包括 $F=L$，此时 $z_F=z_o,\ \rho_F=0$。

## G6454b　重新得到纵次数增长

若 $F'\subseteq F$，则 $H_F\subseteq H_{F'}$，故 $P_{F'}P_F=P_{F'}$。勾股关系给
$$
            \boxed{\quad \rho_{F'}-\rho_F
                               =\|z_F-z_{F'}\|^2\ge0 .\quad}
$$
这独立复得 [G6410](../companion-contacts-20261231/degreeinequality97.md)，不依赖一般截面既约性，也不要求两边都给曲面。等号当且仅当 $z_F$ 已被整个 $H_{F'}$ 固定，即两块的平均纤维类在公共模型上数值相同。
