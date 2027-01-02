# 每一个增量都需要足够多的伴随极点

## G6970a　截到来源的高度

对每个归一单位令
$$
              w_b=\big(\min(E_b,E_j)-a\big)_+,\qquad
                      W=\sum_b w_b .
$$
G6956b 表明 $k w_b\ge(kL-A(\delta_b))_+$，因为 $E_j=a+L$。由 G6969b 和 $\int_0^\sigma N(s)\,ds=kL$ 得
$$
 \begin{aligned}
     W&\ge L+\frac1k\int_0^\sigma N(s)^2\,ds\\
      &\ge L+\frac{kL^2}{\sigma}
        \ge L+\frac{kL^2}{L-h}.
 \end{aligned}
$$
第二行只用平方平均非负，以及 $0<\sigma\le d\le L-h$。从中可以看到若来源高度刚刚高过接收高度，所需的总量还会变大。

## G6970b　先不优化常数

由 $L^2\ge4h(L-h)$ 及 $L>h$，令 $\gamma=4k+1$，上界表须满足
$$
     \boxed{\qquad
            \sum_b(E_b-E_i)_+\ge W>\gamma h .\qquad}
$$
这一证明没有使用 $h$ 在所有根中最大，故可对每个正增量各自使用。在 G6968 的特定选取下，整轨上的 $E_b=a$，其 $w_b$ 均为零。因此
$$
                       \sum_\alpha E_\alpha\ge u(Da+W).
$$
左边按实际根数计，不再按归一质量计。
