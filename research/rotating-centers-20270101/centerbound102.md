# 极点近旁必须给中心簇留下更多次数

## G6809a　同时保留两种纵次数

由 [G248](../rulings-20261219/orders18.md)，原线的两次为 $pC,qC$。以 $y$ 原点作权计算与以 $z$ 原点作计算只差首式平移，最高权值相同。所以原线上 $y^{pC}$ 的项和最高次数 $y^{pB}$ 的项给
$$
                    W\ge Ct,\qquad W\ge Bt-A_c .
$$
另一方面，G6808 中 $Y^{pJ}$ 的系数在首个断点的权不能低于 $-k$，故 $W\le\theta+JZ$。由最低权直线的斜率单调性，G6783 的 $j$ 满足 $j\le J$。若 $j=J$，同一项在两端均取到最低权，末个上界取等。

## G6809b　比只保留一条原线更强

置 $L_*=B-eC$。从 $t\mu\ge W\ge Ct$ 得 $\mu\ge C$。故
$$
 \begin{aligned}
 j&\le J\le L_* ,\\
 (J-C)Z&\ge C+(SC-1)\theta ,\\
 \Delta&\ge (SB-1)\theta+(B-J)Z .
 \end{aligned}
$$
特别 $J>C$，因此
$$
                   \boxed{\quad B>(e+1)C .\quad}
$$
有理函数 $H$ 至少有一个极点，故所有假想的非平凡旋转均满足 $B\ge e+2$。这也排除了 $B=e+1$ 的等差边界，对两种 $p,q$ 次序均适用。
