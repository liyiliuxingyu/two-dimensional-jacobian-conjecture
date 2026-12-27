# 对所有旋转求平均

## G668a　接触次数的一个极小值

以 $\deg_Y$ 记 Puiseux 级数的最高有理幂。令
$$
       \psi=\phi(Y)+zY^I,\qquad
       d_\epsilon=\max\{I,\deg_Y(\phi(\epsilon Y)-\phi(Y))\},
       \qquad a=\frac1N\sum_{\epsilon^N=1}d_\epsilon .
$$
零差的次数为负无穷。这里 $a$ 不是投影次数。对任意非零 $F_1\in\mathbb C[u,w]$ 有
$$
     \deg_Y F_1(Y^N,\psi)\ \ge\
               N\deg_u [w^D]F_1+D a,\qquad D=\deg_w F_1 .   \tag{668}
$$
把 $F_1$ 关于 $w$ 开根。固定其中一根 $w_*$，考察所有 $\phi(\epsilon Y)+z\epsilon^I Y^I$ 与它的差。每个差的次数至少为 $I$，因为 $z$ 是独立变量。选差次数最小的一张图。在其他图，差的次数还不小于该图与所选图之间的截断差次数，理由是两个差相减不增加最大次数。故均值至少为 $a$。对全部根求和，旋转置换根，所得总次数与所选的 $\psi$ 无关，补上首系数即得 (668)。

对于 $\mathcal L(t,u,w)$，$t$ 一般，按 G667 的精确计数有
$$
                   \deg_Y\mathcal L(t,Y^N,\psi)=N a .
$$
在 $t=\gamma_i$ 处专门化只会降低或保持该值。由 G666b 和 (668)，
$$
           N a\ge\alpha_i B_t+q(B_t-M_i)a .
$$
只依赖 $w$ 的因子用 $\deg_Y\psi=B_t$，其余的首系数次数非负。置 $A_*=qa$，于是
$$
         \boxed{\qquad A_*\ge B_t/m_i\quad(\epsilon_i=1).\qquad} \tag{668a}
$$
至少一个标记为一，因此 $A_*>0$。

## G668b　只保留同一中心的根

若在首项 $w/Y^{B_t}$ 处，$F_1(Y^N,w)$ 的根分布中恰有 $c$ 个趋向 $\phi_{B_t}$，这部分可单独估计。与 $\psi$ 同首项的旋转共有 $B_t$ 个，组内的 $d_\epsilon$ 均值是
$$
                 a_{\rm in}=A_*-(q-1)B_t .
$$
其余 $(q-1)B_t$ 个旋转的截断差次数都是 $B_t$。对同首项的根，按 G668a 只用这 $B_t$ 个旋转，根集在该子群下不变，所以这部分总贡献至少为 $c a_{\rm in}$。相对于带独立变量 $w=z'Y^{B_t}$ 的最高次数，代入 $\psi$ 后损失至多
$$
                        c(qB_t-A_*) .                        \tag{668b}
$$
其他根的差次数不变，包括根本身次数大于 $B_t$ 者。这里的损失估计允许 $a_{\rm in}$ 为负。
