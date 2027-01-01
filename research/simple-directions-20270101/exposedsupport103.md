# 第一条边上的常系数项

## G6850a　一个不要求正宽度的设置

采用 [G245](../rulings-20261219/moving18.md)。令 $N=pB,\ M=qB$，在一般固定 $x$、$y$ 无穷处有
$$
      V=\sum_{j\le M} v_j U^{j/N},\qquad v_j\in\mathbb C
          \quad(j>1-N),\qquad
      h_0=\gcd(N,\{j>1-N:v_j\ne0\}).
$$
纵首系数比给 $h_0\mid B$。取 $x=x(u),\ y=b(u)+u^r Y$，其中 $r$ 整数，$x,b$ 对 $u^{-1}$ 为 Laurent 级数，$x$ 非常数。在第一条边上假定
$$
  U=u^{pW}Y^N D(u^{-1},Y^{-1}),\quad
  D(0,0)\ne0,\qquad P(Y)=Y^N D(0,Y^{-1})=a H(Y)^p ,
$$
其中 $W>0$，$D$ 在两个逆变量中为幂级数，$H$ 次数 $B$。假定外积首项为 $c u^{\delta-1}du\wedge dY$，$c\ne0$。

## G6850b　只考虑严格早于体积项的系数

对每个 $v_j\ne0$ 且
$$
                 j>1-N,\qquad Wj/B>\delta-pW
$$
的指标，以及 $H$ 的每个根重数 $\mu$，必有 $B\mid j\mu$。这条陈述将 [G255](../rulings-20261219/link18.md) 证明中的有限截断用于一般宽度。若 $W$ 或 $\delta$ 起初是有理数，可先对 $u$ 作有限幂代入，同时乘上相同正整数。以下逐项证明，避免在换元后直接求和无穷 Puiseux 展开。
