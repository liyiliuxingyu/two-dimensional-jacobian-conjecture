# 在新的截断位置复核投影

## G5558a　两个误差界

按 [G5017](../ramification-traces-20261230/filteragain80.md) 的唯一分解，任一 $b$ 的 Laurent 级数写成 $\sum_{i=0}^3 b^{-i}L_i(w_0)$，投影不增次数，偶部为第零和第二部分。设某个多项式可写为
$$
     P_*(b)=c_* T^s+Q(T)+R(b),\quad
       Q\in\mathbb C((T^{-1})),\qquad \deg_T Q\le z+m .
$$
要求 $\deg_b R<-4m-1$ 及 $\deg_b\operatorname{Even} R<-4(m+z)-2$。将 $Q$ 的常数项移至左边，若其余非零记最高次数为 $d$。

## G5558b　首先排除 $d>2z$

若 $2z<d\le z+m$，则 $m>z$ 且 $d\le3z,\ d<s$。由 [G5080](../ramification-traces-20261230/slotsquadratic80.md)，第三部分的候选次数
$$
                         -4m-1<4d-12z-3<0
$$
的系数非零，因 $\binom{d/s}3\ne0$。记 $\theta=\mu/2$。由 [G5278](../branch-moments-20261231/boundedterms83.md)，$T^s$ 在第三部分的次数至多 $4(s-\theta)-12z-3$，更低。误差也更低，故多项式第三部分非零而次数为负，不可能。于是只需处理 $d\le2z$。
