# 两个高重底值的输入

## G1682a　只保留这次用到的假设

以下取 [G905](../single-20261221/many35.md)、[G1323](../action-20261222/two40.md) 的分拆。各高重底值的首次重数为 $(1,k)$，没有低重根，$u=M=2$。沿用 [G1399](../heights-20261222/contrast41.md) 的数字，写
$$
 \begin{gathered}
 B=k+1=2c,\quad c=A+C+1,\quad A\ge2,\quad C\ge1,\\
 d=2L+kr_0,\qquad L\mid C,\qquad L\mid 2A^2-1,\qquad L\ge1 .
 \end{gathered}
$$
这里 $C$ 表示整数。本节至 G1699 假定 $r_0>0$，称为严格宽度。目标次数的参数 $p>q>1$ 无上界。$M$ 是指定的高重底值数，同非固有值集的分量数须区分。

在 [G1324–1326](../action-20261222/twin40.md) 的坐标中，令
$$
 D=(R-R^{-1})^{2c-3},\quad Z=R+\eta/R,\quad
 \eta=-\beta_-/\beta_+,\quad \eta^{2c-3}=1 .
$$
取关于 $x$ 首一的 $T=U^{1/q}$，设 $N=2c-1$。有
$$
 \begin{aligned}
 T&=x^{2c}\{\mathcal C(x^{-2})+Z/x+O(x^{-4c})\},\\
 \mathcal C(v)&=1+\sum_{j=1}^N a_j v^j,\qquad
 a_j=0\quad(c+L/r_0<j\le N).
 \end{aligned}                                                \tag{1682}
$$
空缺来自两端的次数界，见 [G1325](../action-20261222/missing40.md)。尤其 $L\le c-3$，所以 $a_{2c-2}=a_{2c-1}=0$。

## G1682b　奇矩的必要条件

假设 $\eta\ne1$。记 $h$ 为 $\eta$ 的阶，并令
$$
 M_i=[R^0] D Z^{2i+1},\qquad \mu_i=M_i/M_0,\qquad
 M_0=(-1)^{c-1}\binom{2c-3}{c-1}(1-\eta).
$$
在固定 $U^{1/(2cq)}$ 时，雅可比给出 [G1326b](../action-20261222/moment40.md) 的混合留数式。取指数 $m=2j$，并按 $Z$ 展开，偶幂的加权常数项为零。因 $2j+1<4c$，得
$$
 \sum_{i=0}^{j}\mu_i\binom{j/c}{2i+1}
 [v^{j-i}]\mathcal C(v)^{j/c-2i-1}=0,\quad 1\le j\le N .       \tag{1682a}
$$
下文只用 (1682)、(1682a) 与上述整数条件。$\eta=1$ 时 $M_0$ 为零，须另论。
