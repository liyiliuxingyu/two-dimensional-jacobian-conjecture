# 在有符号体积宽度下复查微分方程

## G6833a　允许宽度为负

G6832 的代入使外积为 $-e u^{\delta-1}du\wedge dY$，其中 $\delta=A_b-e$。令 $n=p d A_b>0$，$U$ 首式为 $P(Y)u^n$。在 $u=\infty$ 展开 $T=U^{1/n}$，取首项 $\lambda u,\ \lambda^n=P$。在固定 $T$ 下求导，
$$
             \partial_Y V=-\frac{e u^{\delta-1}}{nT^{n-1}}
                                  \partial_T u .
$$
故 $V$ 的 $T^{\delta-n}$ 系数 $v$ 满足 $v'=-e/(n\lambda^\delta)$。这一步只要求对 $u$ 具有有限上界的 Laurent 展开。底的 $u^{-\!e}$ 次项和负的 $\delta$ 都不妨碍反演。

## G6833b　有理性与负宽度的区别

令 $F=-n\lambda^\delta v/e$。用首一变量 $T/\lambda$ 展开，$v\lambda^{\delta-n}$ 有理，所以 $F$ 也有理。由 $P$ 为 $L^p$ 的非零常数倍得到
$$
                   F'-\frac{\delta}{d A_b}\frac{L'}{L}F=1 .
$$
这是 [G247](../rulings-20261219/rectangle18.md) 方程的有符号版本。若 $\delta<0$，在根处可能有极，不能直接沿用正权版本的多项式性。下一章逐一检查共振所需的整数。
