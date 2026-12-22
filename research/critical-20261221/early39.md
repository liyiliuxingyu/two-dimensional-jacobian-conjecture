# 整体开根与第一个非零阶

## G1176a　这一节的范围

以下至 G1184 考察 G1161 的代数输入，先设
$$
 q=2,\quad p\ge3\text{ 为奇数},\quad S=p+2=k-u,\quad
       \mu=\delta=1/u,\qquad (u-1)h>1 .                       \tag{1176}
$$
不需要规定根的平均值。取 $Z=\Phi^{1/2}$ 在纵无穷的首一展开，写
$$
             Z=D(t,z)+\sum_{j\ge1}d_j(t)z^{-j},\qquad
               D=[Z]_{\ge0},\quad\deg d_j\le (B+j)h .
$$
这里 $D,d_j$ 是多项式。由 G1164 或 G1165 得 $d_1=0$。固定一处 $b$，这次取局部参数 $f=F(t)$，它与 $t-b$ 只差单位。令 $\alpha_0,\beta_0$ 是普通组和重根组中心的常数项，置 $y=z-\beta_0,\ A=\beta_0-\alpha_0\ne0$。

## G1176b　严格低于两倍普通根宽度

在 G1163 中取 $\lambda=1/2,\ \nu=0$。重根中心可以换成 $\beta_0$，因为 $1/u<1$。对 $0\le a<2c$，取 $f^a$ 项时普通根侧只有 $i=0,1$，其和为 $y+A+O(f)$，对 $y$ 一次。重根侧的降次至多 $ua$。所以
$$
                [f^a]Z\in\mathbb C[y,y^{-1}],\qquad
                     \operatorname{ord}_{y=0}[f^a]Z\ge k-ua .
                                                               \tag{1176a}
$$
这里先把 $[f^a]Z$ 看作在 $y=\infty$ 展开的式子，右端给出的有限 Laurent 多项式正好等于它。尤其 $a<c$ 时无负幂，故每个 $d_j$ 都被 $F^c$ 整除。
