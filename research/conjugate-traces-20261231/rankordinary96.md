# 较低层也没有高重常数片时的秩

## G6366a　在两层之间使用普通根

设 $K\subseteq F'\subseteq F\subseteq F_{\rm c}$，且较低的 $F'$ 满足 $m_{F'}=k_{F'}$。由 G6350，取 $B_i$ 中标号投到较低层指定标号的那些轨道，指标记作 $i\in I'$。由一般纤维分组，
$$
                 \Delta_{F'}=\Delta_F\prod_{i\in I'}T_i
$$
至多差常数。对每个 $i\in I'$，所有因子在参数无穷处全为普通根。由 G6347、G6365，
$$
        \sum_{(a,b)\,\text{归于 }B_i} I_{ab}\ge2,\qquad
                      \deg_x T_i\ge k_F b_i+2 .
$$
只知道较高层 $m_F=k_F$ 时，上式对其他轨道没有这个证明。G6330 算的只是指定标号的上方。

## G6366b　对单个横截同像对的限制

按 G6341 求和并用 G6349 的同一双陪集论证，在以 $H$ 为点稳定子的 $H'$ 传递作用中，
$$
     \operatorname{rank}(H'\curvearrowright H\backslash H')-1
         \le |I'|
         \le\sum_{\{a,b\}\in\mathcal P_{F'}\setminus\mathcal P_F} I_{ab} .
$$
这里右作用按 G6348 理解。两层若只差一个交数一的无序对，则两个方向必须落到同一条 $B_i$，它的 $T_i$ 不可约，纵次数恰为二。$H'$ 的此作用秩为二，故二重传递。这没有限定指标 $[H':H]$ 一定等于二。
