# 一个目标只有一次最高系数

## G875a　精确的假设

从 (865)、(866)、(866a) 及正则性出发，本节假设
$$
                   A=1,\qquad C=k-2,\qquad \deg D=2 .
$$
G864b 的 $U_0(0,w)$ 为常数、$[X]U_0$ 对 $w$ 次数一且首一，也可从次数和正则性重得。写
$$
 \begin{gathered}
      g(X)=X^{k-1}(a+bX+c X^2),\qquad ac\ne0,\\
      D(f)=-a f^2-b f-c,\qquad R=T f^{k-1}
                                  =a+(w+b)X+cX^2 .
 \end{gathered}                                               \tag{875}
$$
本章的 $a,b,c$ 与 G863 的 $c_i$ 区分。

由 $[f^{k-1}]U_0=T$，$T^i f^j$ 在 $i\ge1$ 时全部正则于 $X=0$。因此 $U_0(0,f)$ 即 $T=0$ 上的限制，必须为常数。减去它，得
$$
           U_0=T P(f)+\sum_{i\ge2} T^i U_i(f),\qquad
             \deg P=k-1,\quad \deg U_i\le k-2 ,              \tag{875a}
$$
$P$ 首一。此处 $U_0(0,f)$ 是在 $T,f$ 图上取值。

## G875b　这个首一多项式的第二系数

写 $p_1=[f^{k-2}]P$。在 $X,w$ 上
$$
                    U_0=a+(w+b+a p_1)X+O(X^2) .
$$
由 (866a) 回到 $J_{X,w}=C w^{k-2}$，在 $X=0$ 得
$$
                 (w+b+a p_1)\,\partial_w V_0(0,w)=C w^{k-2}.
$$
所以 $p_1=-b/a$。这一等式需要 $X=0$ 的雅可比条件。单取 $T=0$ 的因子分配不足以推出。
