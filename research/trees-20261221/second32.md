# 另一条曲线在无穷远的第二个小根

## G690a　放大首项消失的区域

在 G686 的假设下，令 $U\to\infty$，置 $\eta=z\,U^{a-m}$。由 (652) 有
$$
       U^\delta H\longrightarrow g_a z+\Gamma_{2,m}z^2 ,
         \qquad g_a\Gamma_{2,m}\ne0.                           \tag{690}
$$
这里下标表示最高次项系数。确实第 $i\ge3$ 项在乘 $U^\delta$ 之前的次数至多是
$$
             -i\delta/2+(1-i/2)/q<-\delta.
$$
收敛性可在 $|U|\le1$ 的稍大圆盘取 (687) 的共同收敛半径，用 Cauchy 估计给 $\Gamma_i,T_i,Z_i$ 的各项系数以 $C^{i+1}$ 作界。各系数多项式的项数随 $i$ 至多线性增长。因此换元后在 $U^{-1}=0$ 邻域对任一固定有界的 $z$ 圆盘正规收敛。对 $t-\gamma$ 除掉 $\eta^L$ 再用 (687a)，第 $i>L$ 项的次数至多为 $-(i-L)(\delta+1/q)/2$。对 $Z$ 的界按 (652a) 同理。所得函数仍满足原方程及所有清分母的有理关系，因为在 $\eta=0$ 的级数中逐项恒等。对于固定充分大的有限 $U$，该参数盘在 $\eta\ne0$ 上仍避开分歧像。事实上 $|V|\ge c'|U|^{b+r\delta}$，而各真轴像由 (655) 有 $|V|=O(|U|^{p/q})$。故它也是实际逆支的延拓。

## G690b　非收缩曲线的次数

右端有非零单根 $z_*=-g_a/\Gamma_{2,m}$。用隐函数定理得到第二个小根 $\eta\sim z_* U^{a-m}$，在一般有限 $U$ 上它只能属于 $C_0$。所以在其完备曲线上
$$
 \begin{aligned}
   v_0&\sim c_1 U^{b+r\delta},&
         t|_{C_0}-\gamma&\sim c_2 U^{-L(m-a)},\\
   J_U|_{C_0}&\sim c_3 U^{-b-(r+1)\delta},&
   (J_U/Z)|_{C_0}&\sim c_4 U^{-b-(r+1)\delta-s}
 \end{aligned}                                                \tag{690a}
$$
各 $c_i$ 均为非零常数。第三式用 $J_U=-\eta^{2r+1}H_\eta/(2r)$ 及该根处 $H_\eta\sim-g_aU^a$。末式用 $Z=-P(U)$。连同 (688a)，还得到 $v_0$ 作为有理函数的次数
$$
                b+r\delta+2r\sum_c n_c
                          =2r\big(m-\sum_c k_c\big).
$$
与全部收缩分量按 $k_c$ 合计，恰为 $2b$。
