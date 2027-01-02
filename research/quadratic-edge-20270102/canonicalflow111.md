# 平移模型的第二阶系数

## G7555a　对每个单项式精确展开

若 $A=\sum A_i p^i$，则
$$
       \zeta^k\pi^i=z^k p^i(1+\epsilon/z)^{k-ri}.
$$
故 $F^\circ$ 的 $z^{k-2}$ 系数和 $G^\circ$ 的 $z^{r-2}$ 系数分别为
$$
 \begin{aligned}
   N^\circ(p)&=\epsilon^2\sum_i \binom{k-ri}{2} A_i p^i,\\
   V^\circ(p)&=\epsilon^2\sum_i \binom{r-ri}{2} D_i p^i .
 \end{aligned}
$$
二项式上标可能为负，按 $m(m-1)/2$ 计算。相应的一次项恰是 [G7553](fixadditive111.md) 的导数表达式。

## G7555b　取实际系数与模型系数的差

令 $\widehat N=N_*-N^\circ$，$\widehat V=V_*-V^\circ$。它们仍为次数至多 $3k,3r$ 的多项式，在 $p=0$ 都为零，因为 $A(0)=D(0)=0$，实际系数也已在 [G7553](fixadditive111.md) 处理。于是
$$
       F-F^\circ=z^{k-2}\widehat N+O(z^{k-3}),\qquad
       G-G^\circ=z^{r-2}\widehat V+O(z^{r-3}) .
$$
这里有符号次数的余项只需在固定超越 $p$ 上理解。
