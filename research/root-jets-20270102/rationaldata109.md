# 只保留根值的独立插值命题

## G7373a　抽象输入

给定域 $K$ 中互异的有限点集 $S$，每点两个非零数 $\lambda_c,H_c$。设 $k,D$ 为正整数，有三个多项式 $\eta,T,C$，满足
$$
 \begin{gathered}
       \deg\eta\le1,\qquad\deg T\le D+1,\qquad\deg C\le2D,\\
       H_c\eta(c)=\lambda_c^k,\qquad
       H_cT(c)=\lambda_c^{k+1},\qquad C(c)=\lambda_c^2 .
 \end{gathered}
$$
不要求 $K$ 代数闭，也不要求 $H_c$ 来自一个导数。我们将证明若 $|S|>2D+2$，则存在 $L\in K[x]$ 满足 $\deg L\le D$，$L^2=C$ 且对每个 $c\in S$ 均有 $L(c)=\lambda_c$。

## G7373b　为什么平方以后还可以取得正确符号

单由 $C(c)=\lambda_c^2$ 看不出不同点的符号能否在一个多项式上同时实现。但两相邻幂给 $T(c)=\eta(c)\lambda_c$，且 $\eta(c)\ne0$。因此若证明整个有理函数 $T/\eta$ 是多项式且次数合要求，则自动在所有点选择了指定值。以下先消去平方关系的误差，再检查该有理函数的分母。不能对 $C$ 任意开一个平方根替代最后的核对。
