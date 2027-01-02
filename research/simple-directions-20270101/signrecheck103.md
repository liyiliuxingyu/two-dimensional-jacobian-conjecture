# 从 Laurent 反演复查低重根方程

## G6848a　只固定一个取根

复核 [G6833](../rotating-centers-20270101/negativewidth102.md)。在特征零域上令 $U,V$ 是 $u^{-1}$ 的 Laurent 级数，系数为 $Y$ 的有理函数。设
$$
       U=u^n P(Y)+\cdots,\qquad n>0,\qquad
 dU\wedge dV=c u^{\delta-1}du\wedge dY,\quad c\ne0 .
$$
假定 $n,\delta$ 均为整数。在 $\lambda^n=P$ 上取 $T=U^{1/n}$，首项 $\lambda u$。用 $Z=T/\lambda$ 反演得到 $u=Z+\sum_{i\le0} a_i Z^i$，各 $a_i$ 都是有理函数。对 $V$ 记 $v_j$ 为 $T^j$ 的系数，则 $v_j\lambda^j$ 有理。

## G6848b　换元后对哪一个变量求导

在 $(T,Y)$ 中比较外积，
$$
       nT^{n-1}(\partial_Y V)_T=c u^{\delta-1}(\partial_T u)_Y .
$$
比较 $T^{\delta-1}$ 得 $n v'_{\delta-n}=c\lambda^{-\delta}$。因此 $F=n v_{\delta-n}\lambda^\delta/c$ 有理且
$$
                     F'-\frac{\delta}{n}\frac{P'}P F=1 .
$$
没有对 $\delta$ 的符号作限制，也没有把固定 $Z$ 的导数当作固定 $T$ 的导数。代入 $c=-e,\ n=p d A_b$ 就是前卷公式。即使 $\delta=0$，反演等式仍成立，但此时不能从 $P$ 的根推出 $F$ 的零点。
