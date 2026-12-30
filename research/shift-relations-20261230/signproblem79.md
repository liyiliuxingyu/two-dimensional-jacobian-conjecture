# 一个平方根的混合系数

## G4942a　独立的系数命题

取 $0<d_i\le1$，写 $a_i=d_i/4$。令 $z$ 为有限多个形式变量。对多重指标 $\nu$，设 $|\nu|=n$。考察
$$
 \begin{gathered}
 \mathcal A(z)=\sum_{|\eta|\le4,\ a\cdot\eta\le1/2}
             \frac{4!}{(4-|\eta|)!\prod_i\eta_i!}
                    \frac{z^\eta}{1-a\cdot\eta},\\
                    S(z)=\sqrt{\mathcal A(z)},\qquad S(0)=1 .
 \end{gathered}
$$
本组要证明当 $a\cdot\nu\le1/2$ 时，$[z^\nu]S$ 非零。若 $n\le2$，这个数为正。若 $n\ge3$，其符号为 $(-1)^{n+1}$。

## G4942b　为什么要控制任意阶

[G4889](../sparse-root-scales-20261230/polynomialinverse78.md)、[G4893](../sparse-root-scales-20261230/extracolumn78.md) 中，设第零组极限的次数为 $p$，正组极限的次数为 $e_i$。对应 $T_\nu$ 在无穷远处的次数至多
$$
                       \sum_i(e_i-p)\nu_i .
$$
在此次数的系数正是上式的 $[z^\nu]S$ 乘上非零的首项因子，详见后文。即使一共有固定个正组，最小正平移量也可很小，故不能给 $n$ 预先规定上界。

此前主要在 $R_0$ 的根处比较极阶。若 $R_0$ 有重根或者若干一次标记在不同的根处消失，逐根比较会出现缺口。这里无穷远的次数法没有共同避根的要求。
