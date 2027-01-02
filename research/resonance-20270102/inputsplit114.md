# 非齐次右端是否还会产生新的条件

## G7728a　沿用前卷的首式与层号

接 [G7727](../six-layers-20270102/generalnext113.md)。沿 [G7712](../six-layers-20270102/generaljac113.md) 取 $k\ge3,a_0\ge1$，写
$$
 \begin{gathered}
     m=3k-1,\quad b=m-3,\quad N=m+b,\quad n=3a_0+1,\\
     u=k+a_0m,\quad v=u-n,\quad S=u+v,\qquad 3S=2+nN .
 \end{gathered}
$$
设 $A,D$ 首一，次数为 $3u,3v$，指数全为正且模 $n$ 余一，并满足
$$
                         uAD'-vA'D=\gamma p,\qquad\gamma\ne0 .
$$
撇号表示对 $p$ 求导。固定 $1\le i<v$，令 $L=S-i$。系数域特征为零，或为素数 $\ell>N$ 且 $uvnL$ 在域中非零。

## G7728b　把两个问题分开

[G7722](../six-layers-20270102/omitfirst113.md) 已表明第 $i$ 层的线性算子像空间余维为一，给定右端有一条可解条件。实际递归时，右端并非任意指定，它由已经求得的各层相乘产生。本卷先证明这条可解条件自动成立，再研究另外的图中多项式性。

后者独立于雅可比低层的延拓。即便能把雅可比方程连续解到第 $v-1$ 层，也不意味着可以同时在各个坐标图中求得两个多项式。
