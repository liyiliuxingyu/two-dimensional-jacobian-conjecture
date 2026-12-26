# 在任意多项式参数曲线上取矩

## G1144a　扩大参数空间

取 G1135 的 $n,m,H_*$。给任意 $D\ge1$，记 $N=nD$，将纵次数换成 $N$，截断换成 $H_*(T^D)$，即
$$
 \begin{aligned}
     U&=v^N+\sum_{i=0}^{N-2}u_i v^i,\qquad Z=U^{1/N},\\
     V&=[H_*(Z^D)]_{\ge0},\qquad M_i=[v^{-1-i}]H_*(Z^D),\\
     \mathcal W_D&:\quad M_i=0\quad (0\le i<N-2D-1),\\
     \sigma_D&=M_{N-2D-1},\qquad g_D=\deg\gcd(U_v,V_v).
 \end{aligned}                                                \tag{1144}
$$
这样有最后 $2D$ 个矩未指定，$\mathcal W_1=\mathcal W$。所有这些代数集均取约化结构。

## G1144b　要证明的形状

若存在 G1136 的反例，它给出的同一个 $H_*$ 在每个 $D$ 下，都使 $\mathcal W_D$ 有一个同构于
$$
                        \mathbb C^*\times\mathbb A^{2D-1}
$$
的开闭连通分量。其上处处 $\sigma_D\ne0,\ g_D\le D-1$。这比只取浸入的参数曲线多保留了一类点，即允许参数导数在有限处同时为零。与 $D=1$ 不同，完整矩方阵不必处处可逆。

注意 $D$ 与前文的全局次数 $D_H$ 无关。此处只乘源的投影次数，没有对可能反例的目标次数参数再加假设。
