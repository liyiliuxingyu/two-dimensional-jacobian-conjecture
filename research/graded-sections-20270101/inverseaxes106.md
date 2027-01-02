# 横坐标在辅助平面上的精确分式

## G7114a　保留每条原线

按底值区分边界零组，$\mathcal Z_\infty$ 为无穷底值，$\mathcal Z_c$ 为有限 $c$。记 $H_c^0$ 为原线 $x=c$ 按 G7109 得到的不可约首一方程。对零组令 $n_O=r_Os_O$。则任意固定 $c\in\mathbb C$ 有
$$
       x-c=\gamma_c\,
        \frac{H_c^0\prod_{O\in\mathcal Z_c} H_O^{n_O}
                      \prod_{j\in\mathcal T:\ c_j=c} L_j^{n_j}}
             {\prod_{O\in\mathcal Z_\infty}H_O^{n_O}},
              \qquad\gamma_c\in\mathbb C^\times .
$$
非缺失曲线上的零只能来自原线且重数一。在缺失曲线上，由 G7104 的零组值群和 G7110 的点次数分别得到各 $n$。这里在一般 $P$ 纤维上 $q$ 是坐标，故一个点上 $x-c$ 的零阶就是该缺失曲线的一般阶。

## G7114b　按所选长点确定常数

记选定的 $p_i$ 的底值为 $c_i$，其局部次数为 $n_i$。分母关于 $q$ 的次数为 $B/g_0$，因为无穷底值全部是零组。各因子都关于 $q$ 首一。若 $c\ne c_i$，在一般 $p$ 上令 $q$ 趋于无穷，则 $x-c\to c_i-c$。所以分子同次，$\gamma_c=c_i-c$。

若 $c=c_i$，分子关于 $q$ 的次数恰比上式分母少 $n_i$。此时 $\gamma_{c_i}$ 仍是非零常数。用不同 $c$ 的等式相减，可把全部特殊底值方程看作同一多项式铅笔的分解。
