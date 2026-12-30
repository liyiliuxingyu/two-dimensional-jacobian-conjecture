# 在零纤维聚类时保留分母

## G3892a　记录每条根的去向

沿用 [G547](../vertical-20261220/axes28.md) 的边界输入。真轴是两两不交的仿射直线。下文计根实际只需它们的正规化为仿射直线。令
$$
  K_i=\deg(W|_{D_i}),\quad n_{ij}=\sum_{P\in D_i\cap E_j}
           \operatorname{ord}_{D_i,P}W,\qquad
                       A_j=\sum_i\lambda_i n_{ij}.
$$
下标 $j$ 遍历所有特殊线，含 $E'$ 或星号线。$W$ 在轴上有限，故在 $W\to0$ 时没有根逃掉。由 [G3885](../double-model-20261230/sdegree65.md)，在 $W\ne0$ 的一般纤维上有分解
$$
       J=C W^{ae}\prod_{\delta=1}^{me+1}(Q-Q_\delta(W)),
            \qquad\sum_j A_j=me+1,\quad C\ne0 .
$$
重根按 $\lambda_i$ 重复。每条 $Q_\delta$ 在零点取局部 Puiseux 根。

## G3892b　测试支的选择

在 $E_j$ 的一般点让 $W$ 趋零，第四个生成元 $S_1$ 取超越值。混合型的 $E'$ 则取一般常数 $Q$。在每个簇内，测量根与该测试支的 $Q$ 差在 $W$ 中的阶，乘积所得总阶等于 $\operatorname{ord}_{E_j}J/k_j$。这是因测试点是除子的一般点，任何单位的剩余均不消失。

混合型 $E_c$ 上有 $Q=\beta/W+c/\beta+O(W^{1/k_c})$，且 $(f-c)^{k_c}/W$ 的极限正比于 $S_1$。故与同簇的一条根之差阶恰为 $1/k_c$。若更高，两个 $S_1$ 的极限相同，违反超越性。
