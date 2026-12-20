# 移动中心后保留下来的局部多项式商

## G505a　结论与常数项例外

用 G504 的各组，记 $D_j=p-jq>0$，$1\le j\le k$，以及关于 $z$ 的多项式商
$$
           Q_{j,\alpha}(z)=
             \left[\frac{\Psi_\alpha(z)}{P_\alpha(z)^j}\right]_{\ge0,z},
                 \qquad\deg Q_{j,\alpha}=D_jm_\alpha .
$$
在 $x$ 根方向，写 $h_{j,\alpha}(z)=H_j(X_\alpha+t^{e_\alpha}z,t^{-1})$，则
$$
 t^{D_j\lambda_\alpha}
       (h_{j,\alpha}(z)-h_{j,\alpha}(0))
       \longrightarrow Q_{j,\alpha}(z)-Q_{j,\alpha}(0).        \tag{505}
$$
极限逐个多项式系数取。若 $\lambda_\alpha$ 在全部组中最大，可以不减两边的中心值。在 $y$ 根方向按 G504c 换变量，所有组都不必减中心值。特别对 $j=k$，有限组的 $Q_{k,\alpha}$ 与 $s$ 无关，因为将 $\Phi_\alpha-s$ 换回 $\Phi_\alpha$ 只影响负幂，$r<q$。

## G505b　自身组的贡献只含真分式

在 (502) 中作本组代入，先把 $z$ 当成超越元。右边显式商 $V/(U-s)^j$ 的极阶恰为 $D_j\lambda_\alpha$，首系数为 $\Psi_\alpha/P_\alpha^j$。接着按 (498b) 展开 $R_{j-1}$。

本组内，各 $x_\nu=X_\alpha+t^{e_\alpha}z_\nu(t,T)$。对 $(x-x_\nu)^{-1}$ 的任意底值系数，再取任意 $t$ 系数，所得关于 $z$ 都是严格真分式。因为除去 $t^{-e_\alpha}$ 后只须展开 $(z-z_\nu)^{-1}$，其分母是 $z-z_\nu(0,s)$ 的正幂，分子与 $z$ 无关。分子 $V_\nu\partial_y V_\nu$ 的各项也与测试变量 $z$ 无关。所以逐项对 $z$ 取多项式部分时，本组在 $R_{j-1}$ 中不贡献。这里不在 $P_\alpha$ 的根上直接给有极点的分式取值。

## G505c　别组最多干扰常数项

对 $\beta\ne\alpha$，令 $d=d_{\alpha\beta}$，在 $z$ 的非负幂中几何展开该组的分母。由 (499) 和 (504a)，若为极根组，$R_{j-1}$ 的 $z^l$ 项极阶至多
$$
     D_j\lambda_\beta-(e_\beta-d)-l(e_\alpha-d).               \tag{505a}
$$
因 $z^l$ 多出 $t^{le_\alpha}$ 和分母的 $l$ 次幂，每一次底值求导仍至少消耗 $q\lambda_\beta$。有限根组有同一公式。此时 $\lambda_\beta=0$，$V_\nu$ 有限，$\partial_y V_\nu=1/U_x$ 的阶为 $e_\beta$，底值求导不降低该界。几何展开的每个 $t$ 系数只含有限个非负 $z$ 幂。

当 $\lambda_\beta\le\lambda_\alpha$，(505a) 对 $l\ge0$ 严格小于 $D_j\lambda_\alpha$。当 $\lambda_\beta>\lambda_\alpha$，有
$$
    e_\alpha-d> e_\alpha-e_\beta
                  \ge(p+q)(\lambda_\beta-\lambda_\alpha).
$$
因 $D_j<p+q$，对 $l\ge1$ 仍严格小于所需界。此比较没有给出 $l=0$ 的同样结论。取各 $t$ 系数关于 $z$ 的多项式部分便得 (505)。对于 $y$ 根方向，额外的常数项见 G502c，它与各固定阶底值导数都趋零。

## G505d　保留一个可检验的充分条件

若对每个 $\lambda_\beta>\lambda_\alpha$ 的组都有
$$
             e_\beta-d_{\alpha\beta}
                         >D_j(\lambda_\beta-\lambda_\alpha),
$$
则该组 $\alpha$ 也不用减中心值。若右侧严格改成弱界而左侧允许相等，只能保证包含常数项的极阶不超过 $D_j\lambda_\alpha$。这时首项的非常数部分仍由 (505) 决定。
