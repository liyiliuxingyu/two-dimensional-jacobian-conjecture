# 第一族只可能来自一个位置

## G4621a　结论及未排除项

在 G4610 的同时例外中，任一第一族共同边必须满足
$$
 \begin{gathered}
          \pi\equiv1\bmod4,\quad i=l\le t,\qquad o_\pi\mid l,
                         \quad l\ge2,\quad n_l\ne g,\\
                \gcd(P_U,P_{-U})\ne1
                   \quad\text{于 }\mathbb F_\pi[y].
 \end{gathered}
$$
由 [G4602](../punctured-graphs-20261230/halfdigit74.md) 和 G4616 至 G4620。最后一条由 [G4465](../digit-edges-20261230/angular73.md) 直接来，$P_U$ 在 G4613 定义。以上全为必要条件，未声称满足它们即可产生共同因子。

尤其 $\pi\equiv3\bmod4$ 时，所有第一族都已排除。在模四为一的素数中，若 $l=1$ 或 $t<l$，同样全部排除。G4608 的十一进样本属于前一种情况。

## G4621b　对剩余次数的影响

由 [G4601](../punctured-graphs-20261230/depthdegree74.md)，可先算第二族允许长度的和。若没有满足本章条件的第一族下标，该和已是共同因子次数的上界。若留下第一族，至多另加
$$
                      \pi^l\deg\gcd(P_U,P_{-U}).
$$
这项不超过原先第 $l$ 位第一族的全长。剩下的第二族不同于第一族，它的两个约化多项式若有共同根就彼此成比例，G4614 中借不同微分方程强制的非零导数不能直接得到。
