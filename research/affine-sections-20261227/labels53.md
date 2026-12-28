# 除法条件及同时恢复标号

## G2547a　所有第一行权重的乘积整除片数

令 $\pi$ 为全部满射的联合映射，$P=\pi(H)$，$J=\pi(H_x)$，$A=\prod_i A_i$。不论是否有第二行权重，由 G2538，
$$
      \prod_i [A_i:A_i\cap J_i]\ \mid\
       [A:A\cap J]\ \mid\ [P:J]\ \mid\ m .
$$
第一步因为 $A\cap J\subseteq\prod_i(A_i\cap J_i)$，第二步用 $A\lhd P$，第三步用 $\pi^{-1}(J)\supseteq H_x$。第二行指标在此乘积中的因子是一，不能把指数估计 $2^{n_i/2}$ 也作为整除因子。

## G2547b　同时的小次数定理

记 $D=\prod_i n_i$。由 G2537，
$$
 m\ge D,\qquad
    m<D\min_i\frac{n_i-1}{2}
       \quad\Longrightarrow\quad w_i=n_i\quad(\text{所有 }i).
$$
事实上若有一项不同，就至少为 $\binom{n_i}2$。在此小次数范围内，各 $J_i$ 固定唯一标号 $y_i$，故存在唯一的联合等变映射
$$
                gx\longmapsto(\pi_i(g)y_i)_i .
$$
它满射，因为 $A$ 在这些标号元组上传递。每个元组恰有 $m/D$ 个原像。当 $m=D$ 时得到同构，全部核的交平凡。在群论层面，自然标号的笛卡尔积确实达到这个下界。
