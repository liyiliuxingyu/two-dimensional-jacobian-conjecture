# 有限同像对的新增交数至少为相对次数

## G6427a　汇总两种上层纵次数

设 $R$ 非一次，$K\subseteq F'\subsetneq F$，$[L:F]>E$。令 $n=[F:F']$，$\delta_F=\delta(C_F)$。由 [G6341](../conjugate-traces-20261231/strictpairs96.md)，新增参数对的总交数为 $(r_{F'}-r_F)/2$。若 $\delta_F=1$，用 G6426 得该数至少 $n$。若 $\delta_F\ge2$，G6410 已使该数至少 $(n-1)\delta_F\ge2(n-1)\ge n$。故
$$
 \boxed{
   \sum_{\{a,b\}\in\mathcal P_{F'}\setminus\mathcal P_F}I_{ab}
        \ \ge\ \max\{[F:F'],\,([F:F']-1)\delta_F\} .}
$$
若 $F'=K$，第二项按 G6411 还可加一。这里按交数计权。相切的一个无序对可能用掉多个单位，不将本式直接读成不同参数对的个数。

## G6427b　对有向轨道的意义

由 [G6350](../conjugate-traces-20261231/generatedsubgroup96.md)，相对次数为一加上所选非指定轨道的次数和。[G6347](../conjugate-traces-20261231/orienteddegree96.md) 对相应的两个方向计数给
$$
                 \sum_{i\in I'}\deg_y T_i
                         \ge 2+2\sum_{i\in I'} b_i .
$$
这一界只要求上层 $[L:F]>E$。较低层有高重常数片时仍成立。它是总和界，尚不能逐个轨道直接约掉求和号。若只选出一个轨道，其次数为 $b_i$，就有 $\deg_yT_i\ge2(b_i+1)$。
