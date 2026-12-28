# 同时计算正则函数和正则二形式

## G2237a　换图的额外幂次

继续只在 G317 曲面上工作。记正则函数环为 $\mathcal R$，$\mathcal M$ 为所有使
$$
                         G(L,w)\,dL\wedge dw
$$
在曲面上正则的系数 $G$。$\mathcal M$ 是 $\mathcal R$ 模。因
$dL\wedge dw=-T^{m-2}dT\wedge dZ$，对 $\mathcal M$ 的换图检验要比正则函数多乘 $T^{m-2}$。过滤只计算系数的权。

由 G2235 的同一最高 $L$ 次数论证，$\mathcal M$ 的分次模中的单项式恰为
$$
                    L^a w^b,\quad a,b\ge0,\quad
                             a\le mb+m-2 .                    \tag{2237}
$$
反向构造时先提出 $L^{\min(a,m-2)}$，剩余最高项由正则函数实现。故 $\mathcal M$ 由 $1,L,\ldots,L^{m-2}$ 在 $\mathcal R$ 上生成。以后用 $R_0,M_0$ 表示两者相应的分次对象。

## G2237b　两个 Hilbert 级数

置 $h=mr+1$，本组的 $h$ 不再用作 G2231 的差阶。按 $a$ 模 $m$ 的剩余类求和，有
$$
 \begin{aligned}
     H_{R_0}(z)&=\frac{1+\sum_{a=1}^{m-1}z^{ra+1}}{(1-z)(1-z^h)},\\
     H_{M_0}(z)&=\frac{\sum_{a=0}^{m-2} z^{ra}+z^{r(m-1)+1}}
                                         {(1-z)(1-z^h)} .
 \end{aligned}                                               \tag{2237a}
$$
确实两个自由增加量是增加一次 $w$，以及增加一次 $L^m w$。两分子顺序相反，次数均为 $r(m-1)+1$。$L$ 本身不要求属于正则函数环。
