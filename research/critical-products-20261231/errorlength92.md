# 正规化余长的缺口

## G6008a　每次下降有一个整数代价

设 $X,Y$ 次数 $qd,md$ 如 G6006，用 [G5871](../cubic-minors-20261231/formalcenters90.md) 的次序取 $U=Y,\ V=X,\ D=md$。按 [G5875](../cubic-minors-20261231/residueclasses90.md) 及 [G1347](../heights-20261222/bound41.md) 记 $e_i=d_i/d_{i+1},\ s_i=R_i/d_{i+1}$，$d_1=D,\ d_2=d,\ d_{\ell+1}=1$。令 $\delta$ 为 $\mathbb C[u]/\mathbb C[X,Y]$ 的向量空间维数。由按 $Y$ 的有界幂基，次数模 $D$ 的每个类的最小值是相应的 $\sum k_i R_i$。将这些最小值减去各类在 $[0,D-1]$ 中的代表，除以 $D$ 后求和，得到差集大小 $\delta$。故
$$
 \begin{aligned}
 2\delta&=1-D+\sum_i(e_i-1)R_i ,\\
 2\delta-(q-1)(md-1)&=\sum_{i\ge2}(d_i-d_{i+1})(s_i-q) .
 \end{aligned}
$$
首式中每位 $k_i$ 的平均值为 $(e_i-1)/2$。余维等于差集大小是按多项式次数过滤逐级计算的结果。

## G6008b　取等的全部情形

各 $s_i\ge q$，且全部取等时末次 $R_\ell=q$。反过来含 $q$ 次元则由 [G5876](../cubic-minors-20261231/leastdegree90.md) 全部取等。因此左端为零恰在 G6006b 的两类。尤其 $d>1$ 且 $q\ge3$ 时必严格。二次例外的 $2\delta=8$，与 [G5545](../separated-heights-20261231/modelthree86.md) 的四个普通结点相符。此处 $D$ 是高坐标次数，使用 [G1347](../heights-20261222/bound41.md) 时应将该节第一部分的 $d$ 换成 $D$。
