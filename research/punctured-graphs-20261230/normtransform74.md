# 范数的变量置换与指数宽度

## G4536a　任意二阶指数矩阵

写 $(z',v')=(\lambda z^\alpha v^\beta,\mu z^\gamma v^\delta)$，本章 $\alpha,\beta,\gamma,\delta$ 为 $M$ 的四个整数项。$d\log f\wedge d\log g$ 在对合下乘 $\det M$，故一般纤维相乘给
$$
       N(z',v')=C_2 z^{d(\alpha+\gamma-1-e_g)}
                         v^{d(\beta+\delta-1-e_f)} N(z,v).
$$
这是有理函数恒等式。当 $N$ 为 Laurent 多项式时，记非零项为 $z^i v^{d-J}$ 乘系数。撇号代换后除去右端单项式，得到
$$
       i'=\alpha i-\gamma J+d(1+e_g-\alpha),\qquad
       J'=d(\beta-e_f)-\beta i+\delta J .
$$
与 [G4524](../digit-edges-20261230/loglaw73.md) 一样，这是非零项集合的置换。仅知道有理恒等式时仍可沿一条边取阶，不能直接置换分子各项。

## G4536b　最高次为负的 Laurent 展开

在 $(*)$ 且 $p<0$ 时，G4535 给出 $N$ 关于 $v$ 的 Laurent 多项式，且
$$
                         r-1\le J\le r-1+d+p .
$$
在任意有限非零 $z_0$ 上，固定一般 $v\ne0$。此时 $A\to\infty$ 会使 $L\to0$，故所有根 $A$ 有界。由 G4533 还得 $B$ 有界，插值知 $N$ 关于 $z$ 也是 Laurent 多项式。因此可以使用上面置换。最高 $v$ 次项的系数正比于 $h_{-Q}^{r-1}$。
