# 不显式计算辅助式展开的第二条检验

## G6825a　直接在多项式环做除法

沿用 G6824。将 $A(w)-z^e$ 作为关于 $w$ 的除式，写
$$
        P=\sum_{b\ge0}\sum_{i<e} w^i (A(w)-z^e)^b c_{ib}(z),
                         \qquad c_{ib}\in\mathbb C[z] .
$$
这是有限次首项除法，$w$ 最高次数 $i+eb$ 互异确保唯一性。代回 $w=X/L,\ z=1/L$，各项恰为
$$
                  (-1)^b X^i W^b L^{db-i} c_{ib}(1/L) .
$$
故 G6822 给出显式条件
$$
               c_{ib}\ne0\ \Longrightarrow\ \deg c_{ib}\le db-i .
$$
尤其 $c_{i0}$ 仅可能有 $i=0$ 的常数。

## G6825b　不必先证明辅助式权为正

在此展开下，若给 $w,z$ 权 $1,-\lambda$，只要 $\lambda>0$，括号的唯一最高项就是 $a w^e$。故每个非零 $c_{ib}$ 对最高权的候选值为
$$
                       i+eb-\lambda\operatorname{ord}_0 c_{ib} .
$$
候选首项的 $w$ 次数互异，因此最高值不抵消。若 $P$ 的最高权小于 $e$，$b\ge1$ 就迫使 $z\mid c_{ib}$，得 $P(w,0)$ 为常数。该途径甚至不要求 $e-d\lambda>0$。下一章再把分支有界性换成纯代数的次数约束。
