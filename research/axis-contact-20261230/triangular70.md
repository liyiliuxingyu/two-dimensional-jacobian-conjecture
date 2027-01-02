# 任意低次多项式下的全局余式

## G4260a　不需要先选目标次数

令 $C\in\mathbb C[W],\ \beta\in\mathbb C$，置
$$
   V=WQ^2-\beta Q-C(W),\quad
   \mathcal L=(Q^2-C')\partial_Q-(2WQ-\beta)\partial_W .
$$
现给定任意 $J\in\mathbb C[W,Q]$，求多项式 $U$ 使 $\mathcal L U=J$。对 $i\ge0,\ n\ge1$ 有
$$
 \begin{aligned}
    \mathcal L(W^iQ^{n-1})
       &=(n-1-2i)W^i Q^n\\
       &\quad +\beta i W^{i-1}Q^{n-1}-(n-1)C'W^iQ^{n-2}.
 \end{aligned}
$$
指数为负的项乘子必为零。若首项乘子非零，减去此式的倍数即可消掉 $J$ 中对应项。若为零，则把该项移入余式，并继续处理低次。

## G4260b　一个可计算的直和

按 $Q$ 次数下降必然终止。所得分解为
$$
           J=\mathcal L U_*+A(W)+Q B(WQ^2),
                  \qquad A,B\in\mathbb C[T] .
$$
其中 $U_*$ 没有任何 $W^iQ^{2i}$ 项。在实际算式中，$A(W)$ 中所有项与 $QB(WQ^2)$ 中所有项都要保留。G4259a 正是后一组在 $C'$ 高阶消失且 $\beta=0$ 时的部分约束。
