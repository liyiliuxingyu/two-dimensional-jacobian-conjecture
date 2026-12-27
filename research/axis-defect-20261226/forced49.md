# 临界像上同一参数的强制零点

## G2071a　计入普通解靠近轴的次数

在 $\mathscr C_{\mathcal B}$ 上取 $a=w+\Phi(t)$。令 $C_0$ 为 $a$ 恒零的全部普通分量，近、远支总数为 $u,v$，$C_1$ 是其余普通部分。此处还有 $e=n+1$ 重的临界轴。对每个轴点 $T=t=t_0$，只取同一参数芽的普通解。对 $C_1$ 中的每条这样的支 $i$ 记
$$
        k_i=\nu_i(t-t_0),\quad h_i=\nu_i(Z),\quad
        b_i=\nu_i(T-t_0),\quad
        s_i=\operatorname{ord}_{t_0}(\Phi(t)-\Phi(t_0)).
$$
由第二图公式 $a=T^m Z+\Phi(t)-\Phi(T)$，
$$
        \nu_i(a)\ge
        b_i^*=\min\{ h_i+\mathbf 1_{t_0=0}m b_i,\
                                   s_i\min(k_i,b_i)\}.       \tag{2071}
$$
恒零坐标的阶取无穷大。这里第一项的加数在 $t_0\ne0$ 时按零解释。上述各值至少为一。

## G2071b　不把同一个零重复使用

由 G325 和 G349，有限零点总阶 $Z_1$ 满足
$$
 \begin{aligned}
     Z_1&\le N(M-Nn-1-v)
                 -(H_*-N)(n(N-1)-u),\\
     Z_1&\ge\max\left\{\sum_i b_i^*,\
                 \tau'(C_0,C_1),\
          \left\lceil \tau'(C_0\cup e\mathcal D,C_1)/e\right\rceil
                        \right\}.
 \end{aligned}
$$
确实 $a$ 在约化轴上为零，在整条厚轴上则有 $a^e=0$，因为一般点上轴的重数为 $e$，取饱和像环后仍成立。使用 G2070a 可得后两项。第一项和其他两项可能使用相同的零，故此处取最大值，不能直接相加。若 $C_0$ 为空，第三项中的厚轴总交长在各单支奇异参数处还可由 G2036 求得，光滑参数处为零。
