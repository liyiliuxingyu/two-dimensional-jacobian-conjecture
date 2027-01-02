# 两个真正边之间的精确余式

## G2865a　相位可以固定在开段上

取 G2858 的一个非零 $\nu$，置 $j=L(S_*-\nu)$，$r=m\nu$，
$$
                  \delta_\nu=\frac{j}{r-1}\in(0,\lambda).
$$
取 G2857 的共同相位，记 $c_\rho^*=c_\rho\zeta^{B\rho}$，首项 $c_{S_*}^*=\kappa$。按 $s^P w^N$ 开根，令
$$
           T_\nu=UV-\sum_{\rho\ge\nu} c_\rho^* U^{\rho/p}.
$$
在 $\delta_\nu<\delta'<\lambda$，按 $s,w$ 权 $1,\delta'$ 有
$$
                     \deg T_\nu<\nu(L+m\delta').
$$
事实上 G2855 在每个位置保证某一相位实现这个界。允许的不同系数列有限，不同列不可能同时实现，因为其差的最高不同项已经达到或超过界。固定列实现严格界的位置是开集，由单项式区间的局部有限性可知。故同一列在整段有效。在靠近 $\lambda$ 处可以同时取全部非零下标，故可选 G2857 的相位。

## G2865b　临界尺度留下一个一次项

在 $\delta=\delta_\nu$，上界变为 $\nu(L+m\delta)=E+\delta$，且必须取等，由 $dU\wedge dT_\nu=\chi U s^{E-1}ds\wedge dw$。若首式为 $s^{E+\delta}D(y)$，$w=s^\delta y$，则
$$
       (P+N\delta)D'-N(E+\delta)D/y=\chi.
$$
所以 $D=A_0 y+c y^r$，其中
$$
                        A_0=-\frac{\chi}{N(E-\theta)} .
$$
若 $c\ne0$，该单项式在稍大的权上仍有次数 $\nu(L+m\delta')$，违反严格界。因此
$$
                T_\nu=s^{E+\delta}(A_0 y+o(1)).               \tag{2865}
$$
在任一 $0<|y|<\infty$ 的紧环域上一致成立，因所有二项展开的首项是单项式，相对余项一致趋零。
