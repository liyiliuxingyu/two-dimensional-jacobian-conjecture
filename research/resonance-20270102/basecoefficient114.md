# 从第一图前往第三图时的潜在极点

## G7790a　一般坐标约定

以下取 $k\ge3$，$a_0\ge1$，次数如 [G7728](inputsplit114.md)。设
$$
 \begin{gathered}
    X=z^k q+Z_*(z),\quad s=z^{-1},\quad
    P=(C-z)q^3-dq^2+Bq,\quad t=q^{-1},\\
                          C\ne0,\qquad \deg Z_*\le k-1 .
 \end{gathered}
$$
两个变换都有有理逆。设第一图雅可比为 $\lambda X$，则另外两张图的雅可比分别为
$$
             \lambda z^{k-2}X,\qquad
             \lambda z^{k-2}\big(z^k+t Z_*(z)\big) .
$$
因为 $dX\wedge ds=z^{k-2}dz\wedge dq$ 且 $dP\wedge dt=q\,dz\wedge dq$。两式都是各自图中的多项式。

## G7790b　两种 Laurent 展开相交

若 $F,G\in\mathbb C[X,s]$，则它们都属于 $\mathbb C[z,z^{-1},q]$。若另知 $F\in\mathbb C[P,t]$，则 $F$ 还属于 $\mathbb C[z,q,q^{-1}]$。在同一个双 Laurent 环中比较单项式，得到 $F\in\mathbb C[z,q]$。

此时若 $F(0,q)$ 非常值，[G7788](branchscope114.md) 在 $z=0$ 排除 $G$ 的全部负 $z$ 次。于是 $G$ 也属于第二图多项式环。
