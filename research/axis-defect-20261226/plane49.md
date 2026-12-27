# 在原平面和正规化参数上各算一次相交

## G2022a　一般有限曲面芽的输入

考虑复光滑曲面间任意有限映射芽
$$
             (z,v)\longmapsto (x,y)=(F(z,v),G(z,v)),
                     \qquad (0,0)\longmapsto(0,0).
$$
写 $S=\mathbb C[[z,v]],\ H=\mathbb C[[x,y]]$，$\mu=\dim_{\mathbb C}S/(F,G)$。本章中 $\ell$ 表示有限长度，即复向量空间维数。取任意过原点的约化目标曲线 $f=0$，允许多支。一般选择 $x$ 并乘单位后，$f$ 是关于 $y$ 的首一 Weierstrass 多项式。置
$$
 \begin{gathered}
 R=\mathbb C[[x]],\quad K=\mathbb C((x)),\qquad
 B=H/(f),\quad C=\prod_i C_i=\prod_i\mathbb C[[t_i]],\\
       x=t_i^{r_i},\quad \delta=\ell(C/B),\qquad
       \mathfrak c=\{u\in C:u C\subset B\}=\prod_i t_i^{c_i}C_i .
 \end{gathered}
$$
$C$ 为 $B$ 的正规化，$r_i$ 是第 $i$ 支的重数。以下 $c_i$ 为目标的导子指数，不能和上卷选支环的导子混用。若有多支，$\delta$ 包含它们之间的相交。

## G2022b　保留源上各因子的全部重数

记 $\Phi=f(F,G)$，将其按不同的不可约因子分成两块 $\Phi=UV$，$(U,V)$ 没有公共因子。每块内保留原因子的全部重数。取
$$
            A=S/(\Phi)=S\otimes_H B,\qquad
            A'=A\otimes_B C,\qquad A_U=S/(U),\quad A_V=S/(V).
$$
$A'$ 是把目标曲线先正规化再拉回的环，允许有幂零元。它通常不是 $A$ 的正规化。目标是从 $I=\ell S/(U,V)$ 求出这两块在 $A'$ 上的交长 $\tau$。尤其关心其中一块是厚临界轴的情形，见 [G1961](../slice-differences-20261226/curves48.md)。
