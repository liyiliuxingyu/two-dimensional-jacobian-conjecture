# 最小多项式与其纵向剩余的首变位置

## G6540a　一般检验

记
$$
       H_x(M)=M^k+a_1M^{k-1}+\cdots+a_k\in F[M],
                         \qquad k=[L:F] .
$$
这里由 [G6280](../omitted-exponents-20261231/generates95.md) 有 $L=F(x)$。记首个非常数 $a_i$ 的下标为 $j$，首个纵向剩余 $\overline a_i$ 非常数的下标为 $\bar j$。纵向剩余指固定一般 $x$ 在 $y=\infty$ 取剩余。

当 $R$ 非一次且 $r_F>0$ 时，[G6284](../omitted-exponents-20261231/uniqueaxis95.md) 给 $k>E=\deg R-1$。由 [G6285](../omitted-exponents-20261231/firstpole95.md)，$i<E$ 的系数是复常数，$a_E$ 确有极点。[G6303](../conjugate-traces-20261231/firstnonconstant96.md) 给 $\bar j=E$。因此
$$
                             j=\bar j=E .
$$
该检验没有给 $R$ 一次时的相同结论。特别首个非常数系数在剩余中化为常数就可以排除 $R$ 非一次。

## G6540b　无需从根单独恢复常数

将 $x$ 改为 $X=x-c$，最小多项式换成 $H_x(M+c)$。各新系数是原来同下标系数加较小下标系数的常系数线性组合与常数。故 $j,\bar j$ 均不变。乘非零常数的横向换元也一样。

下文先在平移后的坐标直接给出首一式，再按这两个位置作比较。这样可以避开选定剩余坐标时的分式线性变换。
