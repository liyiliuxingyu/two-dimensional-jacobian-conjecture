# 在后继图上选择接触最高的一支

## G779a　每个因子都受外积限制

假设 G778b 的后继仍为非终点，记 $G_1$ 为这个图的 $k$ 次多项式，$\eta'=-s'/\rho',\ \ell'=k\eta'\ge2$。在此图开 $Y^N=U$，允许首系数取在 $\mathbb C(z')$ 的有限代数扩张中。将
$$
         R_\zeta=UV-H(\zeta Y),\qquad
                         b_\zeta=\operatorname{ord}_f R_\zeta .
$$
每个 $R_\zeta$ 满足
$$
                 d\log U\wedge dR_\zeta
                        = f^{s'}(df/f)\wedge dz' .
$$
因为 $H(\zeta Y)$ 的微分与 $dU$ 成比例。在 $df/f,dz'$ 下 $d\log U$ 系数阶非负，取导也不会把 $R_\zeta$ 的阶降低，故 $b_\zeta\le s'$。

重选 $Y$ 使 $b_1$ 为全部这些阶的最大者。若 $\zeta\ne1$，因两支之差的阶恰为 $-\rho' j_\zeta/B$，必有
$$
            b_\zeta\le-\rho' j_\zeta/B .
$$
否则两支之差的阶反会严格大于所列值。故 $b=\sum b_\zeta\le s'-\rho'T$。代入 (778a)，用 $\rho-\rho'=k(s'-s)$ 得
$$
                         D\le1+kT .                           \tag{779}
$$

## G779b　提早出现的因子有确定的次数

记 $r_\zeta$ 为 $R_\zeta$ 的首系数。若 $b_\zeta<s'$，由外积的 $f^{b_\zeta}$ 项有
$$
                r_\zeta'/r_\zeta
                     =(-b_\zeta/\rho') G_1'/G_1 .
$$
所以 $r_\zeta$ 是 $G_1^{-b_\zeta/\rho'}$ 的非零常数倍，因为特征零中代数函数的导数为零只可能是常数。它在 $z'=\infty$ 的带符号极阶恰为 $-k b_\zeta/\rho'$。此处可在共同开根中取任一无穷分支计算，阶按 $z'$ 归一。

若 $b_1<s'$，每个因子都适用此式，乘积的首系数次数因而至少为
$$
                    -k(s'-\rho'T)/\rho'=\ell'+kT .
$$
与 (779) 冲突。故 $b_1=s'$。
