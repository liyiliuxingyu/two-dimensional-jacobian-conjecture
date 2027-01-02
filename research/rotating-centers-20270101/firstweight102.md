# 从固定图线向外移动的第一处权重

## G6779a　定义断点

固定 G6778 中的一处 $c$，暂记 $d=d_c$。给 $s$ 权一、$t$ 权 $\tau$，最小权为各系数 $s$ 阶加上相应 $t$ 次数乘 $\tau$ 的最小值。对 $U-h_c,V$ 记为 $\alpha(\tau),\gamma(\tau)$。当 $\tau$ 足够大时，
$$
                \alpha=d,\qquad \gamma=\lambda-d+\tau .
$$
向下首次有其他项并列时记权为 $W$，即
$$
 W=\max\left\{\frac{d-\operatorname{ord} U_i}{i},
       \frac{\lambda-d-\operatorname{ord} V_j}{j-1}
                      \ \middle|\ i>0,\ j>1\right\}.
$$
取最大值时只用各自非零系数。$N=pB,\ M=qB$ 都大于一，故两类非空。

## G6779b　保留面积常数项

令 $t=s^W Y$，若有分母就在有限次根中计算。写最低项为 $s^d P(Y)$ 和 $s^{\lambda-d+W}Q(Y)$。$P(0)\ne0,\ Q(0)=0,\ Q'(0)\ne0$，且至少一方含新项。因 $dU\wedge dV=dx\wedge dt$，直接比较 $ds\wedge dY$ 得
$$
             d P Q'-(\lambda-d+W) P'Q=\lambda .
$$
在此权上等式右端非零。更外的权上右端可能不进入最低项，两种情形须分开。
