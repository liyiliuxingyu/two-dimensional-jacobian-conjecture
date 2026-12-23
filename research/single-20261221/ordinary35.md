# 补出整张普通线

## G865a　只有一个截断多项式

沿 $x=0$ 的普通线，
$$
        X=-\alpha/x-\beta-\sum_{i=2}^{k-1}c_i x^{k-i}+x^k y .
$$
故对固定 $y$ 可以按 $1/X$ 反解 $x$。于是 $w$ 在 $X=\infty$ 的展开从一次项开始。因固定 $y$ 时 $X_w=-\alpha+O(w^{-2})$，固定 $X$ 时
$$
                   \frac{\partial w}{\partial y}
                         =-w^{-k}/X_w .
$$
所以在 $X^{-k}$ 项之前所有系数均是常数，$X^{-k}$ 项系数关于 $y$ 是斜率非零的仿射式。记
$$
 \begin{gathered}
      T=X^k w+g(X),\qquad f=1/X,\qquad
      g(X)=\sum_{i=1}^{k+1} g_i X^i,\quad g_{k+1}\ne0 .
 \end{gathered}                                                \tag{865}
$$
$g$ 正好消去 $X^k w$ 的正次项。反解 $w$ 得
$$
             w=T f^k-\sum_{i=1}^{k+1}g_i f^{k-i}.
$$

## G865b　负幂消失

代入后 $U_0,V_0$ 至多是 $f$ 的 Laurent 多项式，系数为 $T$ 的多项式。在普通图上 $f$ 与 $x$ 相差单位，$T$ 的常数项可取任意值。若有最低负幂，其系数在一般 $y$ 非零，矛盾。所以
$$
                    U_0,V_0\in\mathbb C[T,f] .
$$
限制在 $f=0$ 的两次数恰为 $m,n$，由 G661、G753 及纵参数首项的可逆性得到。一般 $f$ 的次数尚须由下一章的权界判定。
