# 候选组的首项重数不能比指定组小

## G2661a　一个单调性定理

固定 G2649 的指定单轴块和候选的任意多轴实际块。对各轴记 $d_i=p k_i$，指定轴 $d_*=p k$。由 G2141 与 G2660，
$$
       \boxed{\quad
        m=\sum_i t_i J_i k_i
             \ \ge\sum_{i\in I_0} t_i J k
             \ \ge t J k=m_s .\quad}                         \tag{2661}
$$
这里 $m,m_s$ 是两个局部组的首项重数参数，均在原平面层使用，没有乘上临时的换底次数。右端只取指定轴所在的一个组，即使同核有多条指定轴也不对它们重复计数。

## G2661b　更强的步长

任选 $i\in I_0$。候选 $d_c$ 整除 $f_i d_*$，而 $f_i\mid J$，故
$$
                d_c\mid g_s,\qquad r\mid tJ .
$$
G2651 给 $m-m_s$ 被 $n h$ 整除。又 $\beta=h r$ 同时整除 $m,m_s$，且 $r$ 与 $n$ 互素。于是
$$
               \boxed{\qquad m=m_s+n\beta z,\qquad
                                z\in\mathbb Z_{\ge0} .\qquad}   \tag{2661a}
$$
若已知 $m<m_s+n\beta$，只剩相等。若两组的轴像不同，则根本没有选入轴，G2653 已排除承担。
