# 无穷处的活动集合确定一个中间域

## G6458a　相同的平移记录

定义 $i\approx j$，若对所有 $g\in G$ 都有
$$
                      i\in gS\quad\Longleftrightarrow\quad j\in gS .
$$
这是 $G$ 不变的等价关系。含原片的等价类是块，记为 $B_{F_{\rm v}}$，对应它的集合稳定子的固定域 $F_{\rm v}$。选择不同的 $v$ 会把 $S$ 变成一个平移，不改变这一定义，因正规扩张在赋值延拓上传递。

由 G6457，
$$
            F\supseteq F_{\rm v}
                 \quad\Longleftrightarrow\quad m_F=k_F .
$$
从左至右，原块中所有片都与 $o$ 一同属于 $S$。反向若 $m_F=k_F$，则每个平移记录对每个 $F$ 块都是全有或全无，所以原块包含在所定等价类内。

## G6458b　对含一元底的层

按 [G6307](../conjugate-traces-20261231/rationaltest96.md)、[G6314](../conjugate-traces-20261231/depblock96.md)，$m_{F_x}=k_{F_x}$。因此
$$
     K\subseteq F_{\rm v}\subseteq F_x,\qquad
                   [L:F_{\rm v}]\mid C_0 .
$$
若 $R$ 非一次而 $F_{\rm v}\ne F_x$，则由 [G6315](../conjugate-traces-20261231/fixcorner96.md) 有 $F_{\rm v}\subseteq F_{\rm c}$。此时 $m_{F_{\rm c}}=k_{F_{\rm c}}$。特别若角点固定域已有高重常数片，则 $F_{\rm v}=F_x$。

原块是否含有非一元的层不能只靠这一分划判断。[G6322](../conjugate-traces-20261231/retainedfine96.md) 在保留足够细的前缀时给出落在此区间的充分条件。
