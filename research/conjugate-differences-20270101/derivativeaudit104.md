# 交换两种微分的直接验算

## G6929a　两个变量各自固定

用 $\partial_x,\partial_t$ 表示在 $K(t)$ 的两个偏导，唯一延拓至 $\Omega$。在可分情形，延拓与每个域自同构可交换。直接代入得
$$
       \partial_t y_i=\frac1{F_y(x,y_i)},\qquad
       \partial_x g_i=-c\,\partial_t y_i .
$$
这里 $\partial_x$ 固定 $t$，$G_x$ 才固定 $y$。因此对任意有理向量 $a$，
$$
            \partial_x\sum_i a_i g_i=-c\,\partial_t\sum_i a_i y_i .
$$
这同时给出 [G6909](../simple-directions-20270101/intermediateaverage103.md) 的另一种计算。对 G6928 的 $D$，按 Viète 公式，$\sum_{i\in D}y_i$ 是 $T$ 的次高系数取负，因 $r>1$ 不受常数项影响。

## G6929b　常数域的两种情形

若 $a$ 是上述 $D$ 的示性向量，则 $\sum a_i g_i$ 既属于 $K(t,y_0)$ 又被 $\partial_x$ 杀死。由 [G6770](../rotating-centers-20270101/closedtarget102.md)，它属于 $\mathbb C(t)$。结合整性得它属于 $\mathbb C[t]$，如 [G6910](../simple-directions-20270101/leadingtrace103.md)。对一般向量 $a$，只知道和位于分裂域，此时不能直接援引原平面上相对代数闭的论证。

经 $\mathbb C(t)$ 的代数闭包扩张时，$K(t,y_0)$ 作为 $\mathbb C(t)$ 上的函数域是正则扩张，因为特征零且相对代数闭。故此前在该域里得到的生成等式保留，一般纤维不会因此分成几条。该处理未对任意特殊纤维作同样断言。
