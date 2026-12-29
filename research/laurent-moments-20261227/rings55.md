# 局部问题的三个系数环

## G2734a　统一清分母

在 G2141、G2281 的局部图中清除开根分母，记所得底变量为 $X$。令 $Z=P(X)+X^d z$，$d$ 为正整数，$P$ 为固定截断。令
$$
 \begin{gathered}
 U=X^{-A}F(X,z),\quad A\in\mathbb Z_{>0},\qquad
 F=\sum_{j\ge0} X^j F_j(z),\quad F_0\ne0,\\
 [U,V]=(X\partial_XU)\partial_z V-\partial_z U(X\partial_X V)
                      =\gamma X^d,\qquad \gamma\ne0 .         \tag{2734}
 \end{gathered}
$$
因为 $d\log X\wedge dZ=X^d\,d\log X\wedge dz$，截断本身的导数不出现。开根次数并入 $\gamma$。原问题给出 $F\in\mathbb C[X,z]$ 及 $V\in\mathbb C[X,X^{-1},z]$。先在更大的环中考虑解。

## G2734b　三步要求

第一步允许 $V\in\mathbb C(z)((X))$，各阶有理，负次有限。第二步要求每个系数在有限 $z$ 处正则，即 $V\in\mathbb C[z]((X))$。第三步还要求 $X$ 次数有上界。即使第三步成立，反代原平面的坐标后还要查所有遗漏的除子及开根下降。以上各步都保留非零常数 $\gamma$。

[G949](../lines-20261221/allorders36.md) 已有第一步所需的全部代数积分条件。下面补充逆向构造、可选常数、正则化与截断问题。首项条件 G450、G735、G2282 仍可直接使用。
