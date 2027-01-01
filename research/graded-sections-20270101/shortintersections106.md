# 两种直线的逐点交数

## G7124a　短点公式

对短点 $j$，用 G7121 的 $I_O,K$，在固定 $p_0$ 记 $e=\operatorname{ord}_{p_0}D_j(t)$，$e_0=\operatorname{ord}_{p_0}t$。这里 $t$ 是 G7122 的一次式。结合 G7112 和 G7123，有
$$
          \sum_{O\in\mathcal Z}(a_O-1)I_O
                     = c e+\kappa e_0+\sum_{k\in K}p_k^* .
$$
此外，$x-c_j=\eta^{rsR}$，由 G7122
$$
               [v_j^{n_j}](x-c_j)=t^{-rh}D_j^{-rR}.
$$
在 G7114 中比较该系数，并以 $I^0$ 记原线方程 $H_{c_j}^0$ 的限制零阶，得到
$$
 \sum_{O\in\mathcal Z_\infty}n_O I_O=
        r h e_0+r R e + I^0+
        \sum_{O\in\mathcal Z_{c_j}}n_O I_O+
        \sum_{k\in K:\ c_k=c_j}n_k .
$$

## G7124b　特别需要无穷底值的地方

长点时同一横坐标公式成立，只须把 $r h e_0+r R e$ 换为 $n_j\operatorname{ord}_{p_0}D_j$，见 G7120。各项都非负，故任何 $D_j$ 的根都必须在无穷底值零组的像上。两个同底值的不同缺失直线若相交，也必须在这种像上。

短点若 $R>1$，则 $h>0$，$t=0$ 处同样需要无穷底值。即使 $\kappa$ 可能为零，这一结论也不丢失。对 $R=1$ 不加这个条件。
