# 纵首系数的定量界

## G7072a　允许任意高度

令 $\bar E_c=\sum_i\pi_i E_i$，$\eta_c$ 为 G7070 的常值。以 $M$ 记质量向量 $(m_i)$。G7032 的等式写成 $DM=a_c\mathbf1+E$，$a_c=-\nu_c(a)$。与 $\pi$ 作内积得
$$
                    B\eta_c=a_c+\bar E_c .
$$
若有非零多项式 $P$ 满足所有组的 $\nu_i(P)\le tE_i$，$D_0=\deg_y P$，$b=[y^{D_0}]P$，则 G7071 给
$$
         \boxed{\quad
         \operatorname{ord}_c b\ge
               D_0\eta_c-t\bar E_c
            =\frac{D_0 a_c+(D_0-tB)\bar E_c}{B}.\quad}
$$
右侧是局部量，可先向上取整再求和。此论证直接允许实数 $t\ge0$。

## G7072b　再次得到全局纵次界

设 $\Gamma=\sum_c\eta_c$。普通底值 $\eta_c=0$，且 $B\Gamma=\sum_c\bar E_c>0$，因为 $\sum_c a_c=0$ 而正组非空，G7070 的权重严格正。故对上式求和得
$$
                           (D_0-tB)\Gamma\le0 .
$$
这给 G7052 的上界的又一证明，并明确指出严格余量来自哪些底值。它既不调用 G7048 的归纳，也不调用 G7069 的最大值替换。
