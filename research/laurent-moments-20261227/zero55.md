# 首项加任意零次项的完整判据

## G2741a　分类定理

在 (2734) 中取
$$
          U=X^{-A}F(z)+H(z),\qquad F,H\in\mathbb C[z],
                                \qquad \deg F\ge2 .
$$
下列三件事等价。

1. 存在 $V\in\mathbb C[z]((X))$ 满足 (2734)。
2. 存在 $V\in\mathbb C[X,X^{-1},z]$ 满足 (2734)。
3. $H$ 是一次多项式，$\tau=d/A$ 不是整数，且 $F^\tau$ 是多项式。

最后一条也可写为 $H'\in\mathbb C^*$，且把 $\tau$ 化成最简分数 $p/q$ 后，$q>1$ 并且 $F$ 的每一个根重数都是 $q$ 的倍数。下两章证明必要性，G2744 给出显式构造。

## G2741b　先用同余排去共振

取 G2738 的 $m=A$，得 $l\equiv-d\bmod A$，$A\nmid l$，且 $A$ 整除 $l$ 与各个根重数之积。因此 $\tau$ 不是整数，并可选定
$$
                         B(z)=F(z)^\tau\in\mathbb C[z] .
$$
每个根重数至少二。取任一根 $\alpha$，由 (2734) 在 $z=\alpha$ 的恒等式得
$$
                -H'(\alpha)X\partial_X V(X,\alpha)
                          =\gamma X^d .
$$
故 $H'(\alpha)\ne0$。这里即使 $V$ 只有形式意义，逐系数代入也合法。
