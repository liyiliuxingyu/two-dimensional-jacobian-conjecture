# 两个低次数插值式的重新规范化

## G1185a　不用二次目标

从本节起恢复 [G905](../single-20261221/many35.md)，允许 $p>q>1$，$u\ge2$，先取 $M=uh>2$。用其中心化的 $z$ 和 $\beta_b$。设 $Z=\Phi^{1/q}$，取纵无穷的首一根，令
$$
  c_j=B^j\binom{(j-1)/B}j,\qquad
  J_j=c_j^{-1}[z^{-1}]Z^{(j-1)/B},\qquad 2\le j\le u+1 .
$$
因 $0<(j-1)/B<1$，$c_j\ne0$。注意这里 $J_j$ 是系数。由 [G909](../single-20261221/equations35.md)，$\deg J_j\le jh$ 且 $J_j(b)=\beta_b^j$。

## G1185b　多项式恒等式

存在次数分别至多一和 $h+1$ 的多项式 $L,D$ 以及常数 $a$，使得
$$
    \boxed{\quad J_u=F'L+aF,\qquad
                  J_{u+1}=F'D-\frac1c F D'.\quad}             \tag{1185}
$$
这里 $L,D$ 是 [G912](../single-20261221/affine35.md) 的 $L_0,L_1$，$L$ 不再表示 G889 的指数分子。确实，第一式从 $J_u(b)=F'(b)L(b)$ 与 $\deg J_u\le M$ 直接得。第二式由 (909a) 的 $\nu_{u+1}=c$ 得到，按 [G910](../single-20261221/freedom35.md) 除去 $F^c$ 的常数倍后，把余下的 $K_{u+1}$ 乘 $-c/c_{u+1}$ 就是 $D$。于是
$$
            D(b)=L(b)\beta_b,\qquad L(b)\ne0 .
$$
由于 $h+1<M$，$D$ 在此次数界内唯一。
