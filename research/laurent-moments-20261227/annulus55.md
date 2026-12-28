# 在终式和相邻边之间取共同的圆环

## G2856a　哪些局部指标可以传递

回到 G2835 的记号，$b$ 仍是开根次数，$\lambda=b(r_1-D)$，$P=pL,\ Q=qL,\ N=pm,\ M=qm$。这里 $L$ 为正整数，$\theta=L/m$。在 $w=s^\delta y,\ 0<\delta<\lambda$ 上，
$$
        b W(r)=L+m\delta,\quad b(d+r)=E+\delta,\quad
                     r=D+\delta/b .
$$
对每个 $\epsilon_j=1$，置 $\nu_j=r_j/m=S_*-j/L$。因 $r_j$ 为整数，
$$
    r_j>1+\lfloor j/\lambda\rfloor
           \quad\Longleftrightarrow\quad
    \nu_j>\frac{E+\lambda}{L+m\lambda}=\tau(r_1).
$$
若有这样的指标，取 $\sigma$ 为全部 $\nu_j$ 的最小值，选一个 $\delta$ 使 $\tau(r)<\sigma$。G2855 给出同一个相位，使
$$
                      \deg_r T_\zeta < \sigma W(r).
$$

## G2856b　计算常数项的两种次序

取 $H$ 首一，在上段 $U$ 的首项为 $s^P w^N$。各有理幂均按此项首系数一展开，相位写入 $\zeta$。在任一紧子段 $0<\delta<\lambda$ 上，$U/(s^P w^N)-1$ 的所有项都有负权。按二项式展开的 $s^0 w^{-1}$ 系数同样可先按 $s$ 降幂再按 $w$ 降幂提取。确实相对首项，所有 $s$ 指数非正，零指数处只有严格负的 $w$ 幂。故先定 $s$ 次数时只需有限个负 $s$ 指数的因子，继而固定 $w$ 次数限制余下的因子个数。无须交换两个未受控的无穷求和。
