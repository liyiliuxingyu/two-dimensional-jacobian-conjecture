# 用同一个常数平移后求导

## G7357a　一阶平移幂和

在根 $c$ 取 $\tau=x-c$。对 $j\ge1$，令
$$
         T_j=\left[\sum_{i=2}^j\binom ji(-L)^{j-i}P_i'\right]
                       \quad\text{于 }\mathcal A .
$$
这里 $T_j$ 在本段代表导数余式，已不指 [G7351](imagecolumns109.md) 的非负幂部分。因 $P_0=1,P_1=0$，$T_j(c)$ 就是 $m^{-1}\sum_i(t_i-\lambda_c)^j$ 在 $\tau$ 的一次系数。指数中的 $\lambda_c$ 是常数，不能把定义换成对 $\sum_i(t_i-L(x))^j$ 求全导数。

## G7357b　正中心完全没有贡献的指标

[G7329](othermean109.md) 给正中心的每个差 $t_i-\lambda_c=O(\tau^\beta)$。因为 $\beta\ge1/3$，$j=4,5$ 均满足 $j\beta>1$。故这些根不贡献一次项，不需要知道它们在下一尺度的根值。原线的 $v$ 根都等于 $S_0(x)+O(\tau^3)$，$S_0(c)-\lambda_c=-9\lambda_c$。于是
$$
              T_j(c)=\frac j9(-9\lambda_c)^{j-1}S_0'(c),
                              \qquad j=4,5 .
$$
所有比较均可在分数幂级数公共扩张中进行，等式左边只取对称幂和，故回到普通多项式。
