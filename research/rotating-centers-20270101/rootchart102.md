# 清分母后的单项式底图

## G6836a　整指数变换

采用 G6835，作有限次根代入
$$
          x=w^{-g},\qquad y=\beta(w^{-g})+w^{B-1} z .
$$
此时 $w=0$ 对应长边无穷。记两目标为 $P(w,z),Q(w,z)$，它们都是多项式，因为原先只有 $w$ 的有限 Laurent 幂，而零权给所有项非负。且
$$
 dP\wedge dQ=-g w^{e-1}dw\wedge dz,\qquad
                  P(w,0)=H_\infty+\alpha w^{gk}.
$$
纵次数分别为 $pB,qB$，两首系数均为非零常数，由 G6834 和 $gA=B(B-1)$。当 $g>1$，这次代入不是双有理坐标变换，所以不在此图上直接读取原映射次数。

## G6836b　首个断点的实际权

现在原极点附近的 $x^t(y-\beta)$ 就是 $z/w$，而首个断点 $y-\beta=x^{-1-S\theta}Y$ 对应
$$
             z=w^{-\lambda}Y,\qquad
                  \lambda=e-gS\theta=\frac{e-g\theta}{d}.
$$
按 G6829，$0<g\theta=gk/p<1$，因为 $gk<e\le p$。故 $\lambda>(e-1)/d\ge1$ 且 $e\lambda>d$。权 $1,-\lambda$ 下 $P$ 的最高权恰为 $gk<e$。在 $d>2$ 时不要求 $gk<\lambda$，这就是 G6824 放宽权界的用途。
