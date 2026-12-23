# 模任意二次幂的有限 Laurent 表示

## G1759a　统一的半径界

对 Laurent 多项式 $P(w)$，把其所有非零项幂次绝对值的最大值称为半径，零式半径取零。记
$$
       W=1+4z/w,\quad E_z=z\partial_z,\quad T=W^{-1}E_z ,
       \qquad F(z)=f(zw^4).
$$
这里 $W=(z/t)\,dt/dz$。对每个 $a\ge1$，有整数 Laurent 多项式 $P_1,\ldots,P_{a-1}$ 使
$$
 \begin{aligned}
      F&\equiv P_0+\sum_{j=1}^{a-1}2^j P_j\pmod {2^a},\\
      P_0&=zw,\qquad \operatorname{rad}P_j\le28j-12
                                             \quad(j\ge1).
 \end{aligned}                                                  \tag{1759}
$$
此处 $\operatorname{rad}$ 只表示上述半径。把 $w$ 代回 $1+z$ 后即为通常的幂级数同余。以下证明同时给出计算方法。

## G1759b　每步的线性算子

将 (1758a) 换元并除以 $w^3$，置
$$
        R(B)=w^{-3} B(1-TB)^3 -zw(1-TB+T^2 B).
$$
则 $R(F)=0$。模二时 $T=E_z,\ T^2=T$。在 $P_0$ 处按增量 $g$ 取线性项，
$$
            L(g)=g+z E_z g,\qquad L^2=1\pmod2 .
$$
确实 $1-E_z P_0=w$ 模二，且 $z E_z$ 只保留奇次项并升一次，平方为零。这在 Laurent 环中也成立，因为 $w=1+z$ 展开到模二幂级数环是单射。对 $B\equiv F$ 模 $2^j$，取 $P_j$ 为 $L(-R(B)/2^j)$ 模二的任一逐系数零一代表，则 $B+2^jP_j\equiv F$ 模 $2^{j+1}$。
