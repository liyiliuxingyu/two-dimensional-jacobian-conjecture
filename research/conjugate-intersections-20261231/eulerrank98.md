# 只剩一个垂直方向时的平方条件

## G6483a　欧拉数确定秩

设 $u_I=\operatorname{rank}Q$，例外曲线共 $l$ 条。$Y$ 有理，$\chi_c(Y)=2+\operatorname{rank}\Lambda$。由 [G6388](../companion-contacts-20261231/boundaryadjacent97.md)，边界有 $l+1$ 条射影直线，交图为树，Euler 数为 $l+2$。相减得
$$
                  \chi_c(T_I^o)=1+u_I .
$$
若 $u_I=0$，G6482 给 $c_I=1$ 及 $r_I=N_I=\sigma_I$，不要求 $T_I^o$ 同构仿射平面。此时 $\det M_I=\beta_I^2 r_I$，不一定等于 $r_I$。

## G6483b　秩一

若 $u_I=1$，取 $Q$ 的生成元 $q$，则 $q^2=-c_I$，$c_I$ 为正偶数。G6482 的 $w$ 是 $q/c_I$ 的整数倍，因此有必要条件
$$
                   \boxed{\quad N_I-r_I c_I\text{ 为整数平方}.\quad}
$$
这里允许平方为零。若 $c_I=1$ 而 $u_I$ 未知，则 $Q^\vee=Q$，故 $N_I-r_I$ 必为偶数。更一般地，$|\det Q|$ 为奇数时 $u_I$ 必为偶数，因为模二约化为非退化交替型。
