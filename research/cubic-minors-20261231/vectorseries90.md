# 两个独立标量下的向量展开

## G5853a　先让次数比与首系数独立

以独立变量 $p\ne0,\ y$ 代替 $R/S^2,\phi$，在 $B$ 的无穷完备化中写
$$
    \frac{(1+y xU/s)^2}{1-x/(ps^2)}
              =\sum_{j\ge0}s^{-j}V_j(p,y).
$$
每个 $V_j$ 是 $1/p,y$ 的多项式向量。确实展开几何级数，$x^n(xU)^i$ 的权为 $n+mi$，故乘 $s^{-2n-i}$ 后在每个坐标上至多为 $-2n+\lfloor n/m\rfloor$ 次。于是每个系数只需有限项，且可代入趋于非零常数的 $p$ 和有界的 $y$。

## G5853b　常数层

置
$$
 W=xU+ms=xQ'-mQ+(3xP'-2mP)z .
$$
由 $\deg(xQ'-mQ)\le m-2,\ 3\ell<2m$，有 $\operatorname{wt} W<m$ 且 $W\in\mathcal V$。故
$$
                     V_0(p,y)=(1-my)^2\cdot 1 .
$$
因为 $xU/s=-m+W/s$，且 $W^2$ 的权严格小于 $2m$。代回 $s=S,\ p=R/S^2,\ y=\phi$ 得 $\mathcal T$，其中 $p\to a_2,\ \phi\to2$。又 $H(S')^2/R\to e^2/a_2$，故 G5852b 的多项式是常数，等于
$$
                     \frac{e^2}{a_2}(1-2m)^2 L(1).
$$
