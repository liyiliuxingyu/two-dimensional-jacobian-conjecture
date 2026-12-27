# 同一轨道上的多重扣除

## G2564a　至少两个不同的核

令 $I$ 为 $X$ 同时承担的一族多次真分裂商的指标，按核去重且 $|I|\ge2$。记商曲面亏格为 $g_i$。由 G2537、G2562，
$$
  m\ge D=\prod_{i\in I} n_i,\qquad 2g_Z-2>3m/5 .
$$
因每个 $n_i\ge15$，有
$$
         \sum_i n_i\le 2D/15,\qquad
         \sum_i 2g_i<\sum_i n_i .
$$
第一式先对两个因子取倒数相加，再逐次添因子。第二式由 G2426a。故
$$
        m-\sum_i n_i\ge13m/15,\qquad
           2g_Z-2-\sum_i 2g_i>7m/15 .                        \tag{2564}
$$
这避免了把仅分别成立的 $g_Z\ge g_i$ 直接相加。

## G2564b　逐高度相加也合法

取同一内点经线 $\tau$，只对它在商中非平凡的那些指标求和。若没有这些指标，要求为零。否则由 (2563)，
$$
 \begin{aligned}
  \operatorname{ind}_X(\tau)&\ge
       m\max_i\frac{E_i-1}{n_i}\ \ge\ \sum_i(E_i-1),\\
  |\operatorname{supp}_X(\tau)|&\ge
       m\max_i\frac{E_i}{n_i}\ \ge\ \sum_i E_i .
 \end{aligned}
$$
两处末式都用 $m\ge\sum_i n_i$。只有一个商时仍有片数、亏格和逐高度三种不加余量的下界，分别用 G2537、G2422、G2563。
