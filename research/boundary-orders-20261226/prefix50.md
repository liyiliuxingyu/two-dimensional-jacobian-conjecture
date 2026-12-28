# 共同截断决定的整数

## G2127a　次数只剩一个比例常数

令 $d_0=N/h$。对 G2123 的匹配曲线写 $w(\Gamma)=d/d_0$。本节 $w$ 是正整数，不指 G2119 的逐根指数。把 $\psi(\zeta Y)$ 的不同取值列成集合 $\mathcal P$，$\zeta^N=1$。置
$$
  n_0=J+\sum_{\substack{\phi\in\mathcal P\\ \phi\ne\psi}}
                 \deg_Y(\phi-\psi),\qquad C_*=(n_0-1)/h .
$$
则
$$
             n_\Gamma=w(\Gamma)n_0,\qquad C_*\in\mathbb Z .    \tag{2127}
$$
确实每个不同截断有 $w(\Gamma)$ 个根，除 $\psi$ 自身的组外，组与组的比较只看到截断。其余差的次数均为 $h$ 的倍数，而 $J=1-N$。至少有 G2125 的一条匹配曲线，所以 $n_0\ge0$。

## G2127b　只用目标无穷端计算有限交数

对两条匹配曲线记 $w=w(\Gamma),w'=w(\Gamma')$。取 $\Gamma$ 的一个共轭 $W$，截断为 $\psi$。求和取 $\Gamma'$ 截断也等于 $\psi$ 的根，若同像则删去 $W$ 自身。定义
$$
          \mathcal B(\Gamma,\Gamma')=
                 \frac wh\sum_{W'}(-N-\deg_Y(W-W')) .
                                                               \tag{2127a}
$$
则
$$
 \mathcal B(\Gamma,\Gamma')=
    C_*ww'-\begin{cases}
        I(\Gamma,\Gamma'),&\Gamma\ne\Gamma',\\
        2\delta_\Gamma-1,&\Gamma=\Gamma'.
    \end{cases}                                               \tag{2127b}
$$
特别它是对称的整数，与取哪一支 $W$ 无关。

异像时直接在参数上取 $\Gamma'$ 方程的次数。不同截断组共给出 $ww'(n_0-J)/h$，相同截断组给出 $-Nww'/h-\mathcal B$。同像时方程换为 $f_v$，因少一个根需加回 $Nw/h=d$。这时 $\deg_t f_v(u(t),v(t))=2\delta_\Gamma+d-1$。一种纯代数的核对是取 $\mathbb C[u]$ 上的两组基 $1,v,\ldots,v^{d-1}$ 与 $1,t,\ldots,t^{d-1}$。基变换行列式次数为正规化余长，迹配对行列式变为它的平方倍。两判别式分别是 $f_v$ 和 $u'(t)$ 的范数乘常数，而多项式的范数关于 $u$ 的次数等于原参数次数。后者可由各线性因子逐个取范数得到。
