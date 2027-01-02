# 第一个有理式的单极点

## G7610a　较小目标的非零根

记 $\mathcal D$ 为 $D$ 的非零根集。由 [G7608](toprational112.md) 的微分式，每个 $\beta\in\mathcal D$ 都是单根且 $A(\beta)\ne0$。在零点，两个单零相消。因此存在首一三次多项式 $Q$ 使
$$
       \frac AD=Q+\sum_{\beta\in\mathcal D}\frac{a_\beta}{p-\beta},
        \qquad
       a_\beta=\frac{A(\beta)}{D'(\beta)}
             =\frac{k A(\beta)^2}{\gamma\beta}.
$$
此处用 $\gamma\beta=k A(\beta)D'(\beta)$。每个系数均非零，但其和可以发生相消。

## G7610b　需要的两个负次系数

记 $w_i=[p^{3-i}]h$，由 [G7608](toprational112.md) 得
$$
       Q=p^3+w_1 p^2+w_2p+w_3,\quad
       w_4=\sum_\beta a_\beta,\qquad w_5=\sum_\beta\beta a_\beta .
$$
特别 $w_4$ 就是有理函数 $A/D$ 在有限点的留数和。因系数为复数，不能把 $A(\beta)^2$ 当成绝对值平方来证明非零。后文先不除以这个和。
