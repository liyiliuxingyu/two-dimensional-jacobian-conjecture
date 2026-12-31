# 在每个横坐标处限制不同补轴的总贡献

## G6374a　逐个底值计数

承 G6372，令 $r=\deg_y\Delta_F$。在各完备正规化上对 $x-c$ 数零点，由 [G6338](../conjugate-traces-20261231/noverticalline96.md) 每个分量的 $x$ 非常数。对固定 $c$，
$$
                 \sum_{A:\,x|_A=c}r_A f_A I_A\le r .
$$
差额恰为仿射处 $x=c$ 的支和长边参数无穷上趋向 $c$ 的支所给的零阶总和。若 $c$ 是 [G6331](../conjugate-traces-20261231/paramends96.md) 的普通极限，后一项由 [G6363](../conjugate-traces-20261231/ordinaryram96.md) 至少为二。若 $d_c>0$，后一项至少为趋向该高重根的点数，不必等于 $d_c$。

## G6374b　原函数次数的总式

取 $\mathcal H$ 在每一分量上的次数之和。对参数无穷处横坐标趋向高重根的点 $P$，令 $s_P$ 为 $y$ 的极阶，$r_P$ 为 $x-x(P)$ 的零阶。由 G6373 和 [G6364](../conjugate-traces-20261231/highcharge96.md)，
$$
 \sum\deg\mathcal H
    =\sum_{A:\,s_A>r_A}(s_A-r_A) f_A I_A
           +\sum_{P}\max(0,s_P-r_P) .
$$
在 $m=k$ 时第二项消失。第一项中每一条轴都在高重根处，因为 [G248](../rulings-20261219/orders18.md) 已排除低重方向。于是若 $m=k$，为支撑所有分量的原函数，至少要有一条 $s_A>r_A$ 的补轴，其 $W_F$ 像与 $C_F$ 相交。这比只从 $y$ 的极点判断更严格。
