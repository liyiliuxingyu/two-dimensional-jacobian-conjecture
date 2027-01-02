# 在一般竖直线无穷远控制所有共轭

## G6279a　不固定中间域

另从任意矩形假想反例出发，设 $L=\mathbb C(x,y)$，$K=\mathbb C(U,V)$，$L^*$ 为正规闭包。记 $N_y=pB,\ D_x=pA>N_y$，$P_0(x)=[y^{N_y}]U$。对任意 $K$ 嵌入 $\sigma:L\to L^*$，令 $X=\sigma x$。以下推广 [G346](../contact-20261220/symmetry20.md) 的导数估计，允许 $X$ 不在 $L$ 中。

在 $y=\infty$ 的任一延拓赋值处，将正规闭包嵌入系数域为 $\overline{\mathbb C(x)}$ 的 Puiseux 级数域，记 $d(H)$ 为最大的 $y$ 指数，零取负无穷。导数唯一延拓，逐项微分即给该延拓，故
$$
             d(\partial_x H)\le d(H),\qquad
             d(\partial_y H)\le d(H)-1 .
$$
同一结论也可由特征零的完备局部域开根及系数代数扩张得到。

## G6279b　没有正的横坐标极阶

括号 $[G,H]$ 定义为 $dG\wedge dH$ 对 $dU\wedge dV=dx\wedge dy$ 的比。它与各嵌入相容。令 $\mathcal D_X H=[X,H]$，则
$$
             \mathcal D_X^{N_y}U=N_y!\,P_0(X).
$$
每次作用至多使次数增加 $d(X)-1$。若 $d(X)>0$，左端次数至多 $N_y d(X)$，右端恰 $D_x d(X)$，矛盾。因此
$$
                    \boxed{\quad d(\sigma x)\le0\quad}
$$
对所有嵌入、所有延拓同时成立。这里无需取前述节点的临界尺度，也没有预设平行直线在共轭之下仍为直线。
