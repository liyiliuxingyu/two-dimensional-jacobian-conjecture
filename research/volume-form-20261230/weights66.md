# 一般直线怎样遇到特殊底线

## G3945a　用当前的三个函数

在 G3936 停止后的商面 $Y$ 上仍记 $WT=P(V)$，但 $V$ 未必是原低次目标。$P$ 的不同根记 $a$，重数为 $k_a$。令 $L_a$ 表示 $W=0,V=a$ 的整条线，$\widetilde L_a$ 表示 $T=0,V=a$ 的整条线。两者相交于一点，该点及其在 $Z$ 的原像都可以用一般 $t$ 避开。

在一般 $t$ 直线的 $y$ 坐标中，令 $d_a$ 为 $W=0,V=a$ 各点上 $V-a$ 的零阶之和。它等于到 $L_a$ 的交数，允许重数。一般直线不包含在其中。于是
$$
    0\le d_a\le v,\quad w=\sum_a k_a d_a,\quad
                   w'=\sum_a k_a(v-d_a).
$$
允许某个 $d_a$ 为零或等于 $v$。不把约化分量条数和加权和混用。

## G3945b　一个长度固定的表

每个 $d_a$ 重复 $k_a$ 次，并按非增顺序排为 $d_1,\ldots,d_M$。写
$$
      \theta=w/v,\qquad
      G(s)=\sum_{i\le\lfloor s\rfloor}d_i+
                   (s-\lfloor s\rfloor)d_{\lfloor s\rfloor+1}
$$
在 $0\le s<M$ 使用，$G(M)=w$。后面将用到 $L_*=w-G(\theta)$。因为 $0<\theta<M$，该数总有定义。它可以只由一般直线与这些特殊线的相交情况计算，不要求知道分歧曲线的 Puiseux 级数。
