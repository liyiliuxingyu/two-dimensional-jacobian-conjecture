# 一条传递轨道同时承担多个商

## G2537a　多商次数定理

以下回到一般有限群和目标盘，完全去掉两图假设。设 $H\le S_X$ 在 $m$ 个点上传递，给定非空有限族满射
$$
         \pi_i:H\longrightarrow P_i,\qquad
         A_{n_i}\le P_i\le S_{n_i},\qquad n_i\ge13 ,
$$
**各满射的核两两不同**。对 $x\in X$ 置 $J_i=\pi_i(H_x)$，$A_i=A_{n_i}$。定义
$$
 w_i=\begin{cases}
       [A_i:A_i\cap J_i],&A_i\not\subseteq J_i,\\
       2^{n_i/2},&A_i\subseteq J_i .
       \end{cases}
$$
在这些假设下有
$$
                    \boxed{m\ \ge\ \prod_i w_i .}             \tag{2537}
$$
点的选择只共轭各稳定子。若有一项取第二行，结论还可改为严格大于。证明中仅在 G2545 对非交换单因子的外作用使用 Schreier 定理。

## G2537b　各项的意义

第一行的指数至少 $n_i$。由 [G2412–2413](../far-orbits-20261227/smallindex52.md)，若小于 $\binom{n_i}2$，则交恰为一点的稳定子，从而 $J_i$ 自身也固定唯一标号。第二行严格大于 $\binom{n_i}2$，在十三处平方比较成立，每增一号，左侧乘 $\sqrt2$，右侧乘 $(n_i+1)/(n_i-1)$。以下给出乘积证明，允许 $H$ 保持非平凡分块。
