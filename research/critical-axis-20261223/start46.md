# 回到严格宽度的两个端点

## G1755a　本文首个问题

沿用 [G1682](../odd-moments-20261222/strict45.md) 的两底值分拆。各高重底值首次重数为 $(1,2c-1)$，没有低重根，$u=M=2$。本节至二进分析结束均假定 $r_0>0$。有
$$
 \begin{gathered}
 c=A+C+1,\quad A\ge2,\quad C\ge1,\quad
 L\mid C,\quad L\mid 2A^2-1,\quad L\ge1 ,\\
       \eta=-\beta_-/\beta_+,\qquad \eta^{2c-3}=1 .
 \end{gathered}
$$
[G1692](../odd-moments-20261222/powers45.md) 已在 $c$ 为三的至少二次幂时给出 $\eta=1$。这次证明二的幂次的相同结论，并对附加奇因子给出一个可以逐项检验的判据。

设 $\eta\ne1$，阶为 $h$。记
$$
 M_i=[R^0](R-R^{-1})^{2c-3}(R+\eta/R)^{2i+1},\quad
 \mu_i=M_i/M_0,\quad \mathcal C(v)=1+\sum_{i=1}^{2c-1}a_i v^i .
$$
所用条件为 [G1682a、b](../odd-moments-20261222/strict45.md) 的奇矩方程及空缺
$$
                  a_j=0\qquad(c+L/r_0<j\le 2c-1).             \tag{1755}
$$

## G1755b　为何要保留一段系数

在二进赋值下，最后两个位置的余数可以同时为零。下文引入能随 $c$ 改变的偏移，精确求出所选系数的赋值。还要检查这个偏移没有离开 (1755)。为此同时用到 $L$ 的两个整除，不能只用 $L\le c-3$。
