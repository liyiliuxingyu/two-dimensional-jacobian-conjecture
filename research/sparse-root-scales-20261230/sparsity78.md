# 有限项数下的相对宽度下界

## G4848a　标量问题和新结论

在复数上，取 $B,p\in\mathbb C[w]$ 和 $c\ne0$。沿用 [G4768](../adjacent-coefficients-20261230/criterion77.md) 的全部假设，
$$
\begin{gathered}
 B(0)=0,\qquad p(0)=-4,\\
 p(p-2wp')=(6wB^2-4)p-3w^2B^4+12wB^2-48cw .
 \tag{4848}
\end{gathered}
$$
置 $q=\deg B,\ s_0=\operatorname{ord}_0 B,\ D=q-s_0$。本卷先证明如下限制。对每个固定正整数 $r$，存在 $\epsilon_r>0$，使每个至多含 $r$ 个非零项的解都满足
$$
                          D\ge\epsilon_r q .
$$
常数不依赖系数、重数或各个指数。未给出可计算的最优下界。

## G4848b　与前卷结论的方向

[G4827](../adjacent-coefficients-20261230/gapproof77.md) 从截断方程推出相邻三项式在无界次数序列上必须 $D=o(q)$。本卷直接排除项数有界且 $D=o(q)$ 的序列。二者合用即得相邻三项的可能次数只有有限多个。两个重根极限也受此约束。无需将前卷的短段证明当作前提。

这只涉及式 (4848) 的输入。[G4775](../adjacent-coefficients-20261230/leancriterion77.md) 已将一组真实输入与平面反例联系起来，尚无此类输入。排除所有这些输入也不足以证明一般二维雅可比猜想。
