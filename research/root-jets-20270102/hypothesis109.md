# 由圆盘对称到目标函数的一个必要检验

## G7328a　本卷起始的专门假设

在 [G247](../rulings-20261219/rectangle18.md) 的普通矩形上，记两目标为 $F,G$，纵次 $uB,vB$，$u>v>1$ 互素。沿用 [G7308](../local-quotients-20270102/manycenters108.md)，假设纵首系数 $a(x)^u$ 有 $R\ge2$ 个不同根，均为高重根且在 $\gamma=3$ 时取到 [G7297](../local-quotients-20270102/descendingpath108.md) 的局部下界。没有低重根。令 $h$ 为这些根给出的首一无重多项式。由 [G7303](../local-quotients-20270102/modulusthree108.md)、[G7314](../local-quotients-20270102/highratio108.md)，
$$
 \begin{gathered}
       B=3k,\quad k\in\{3,4,5,6\},\quad \mu=3k-1,
       \qquad R=kD,\quad D\ge1,\quad A_c=3\mu,\\
       u=k+a_0\mu,\qquad
       v=k-1+a_0(\mu-3),\qquad a_0\in\mathbb Z_{\ge0}.
 \end{gathered}
$$
下文只要 $k\ge3$ 就保留参数 $k$。可缩放 $G$ 令 $[y^{vB}]G=h^{3\mu v}$。

## G7328b　为何选用次数较低的一侧

本卷先检验这样的附加假设，存在非恒等复仿射变换保留 $h$ 的根集。因该集合有限且至少两点，仿射变换的某个正幂固定两个点，故为恒等。平移固定点后写成 $x\mapsto\zeta x$，其中 $\zeta$ 的阶 $d\ge2$。不先假设它保持任何纵根或目标值。

以下对较低纵次的 $G$ 取根，对 $F$ 作对应反演。关键是要控制到 $3v$ 阶。若直接换成 $3u$ 阶，后面的幂和计数未必足够。这个选择不要求 $G$ 的所有根在正末组中具有相同的下一项。
