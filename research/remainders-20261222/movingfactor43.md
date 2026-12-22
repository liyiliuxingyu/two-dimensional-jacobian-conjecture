# 改用一次余式作变量

## G1578a　两个有理函数

现有 $r\ne0$。由 (1577) 的最高次，存在 $t_0\in\mathbb C[w,w^{-1}]$ 使
$$
             G=\frac{g}{w}(T-t_0),\qquad g=\frac{3r^2}{8}.
$$
在 $\mathbb C(w)$ 上以 $G$ 作变量，令
$$
       R=A w^4 G^2+B(w)G+C(w),\qquad A=r/g^2 .
$$
$B,C$ 均为 Laurent 多项式。代 $G=0$ 到 (1577) 有
$$
        C^2=-\tfrac83\left(b(w)-\frac{r^3}{16w^4}\right),\quad
           W=\tfrac38(Aw^4G+B)(Aw^4G^2+BG+2C).               \tag{1578}
$$
若 $C^2$ 中常数及负四次系数都不为零，它在 $\mathbb C^*$ 有单根，不可能是平方。故 $C$ 为常数或 $c w^{-2}$，$c\ne0$。

## G1578b　把 $B$ 限制到四个系数

在 $w\to\infty$ 取 $T=w x$，$x$ 自由。$W$ 极阶恰为八，由 G1575b 和 (1577) 得 $G=O(1)$，从而 $t_0=O(w)$。同样 $[T]R=O(w^3)$，因此
$$
                  B=\frac w g\big([T]R+2r w^2 t_0\big)
                           =O(w^4) .
$$
在 $w\to0$ 取 $T=u/w^2$，由 $G$ 的原定义和 G1576a，$G=O(w^{-3})$，故 $t_0=O(w^{-2})$。又 $[T]R=O(1)$，同一式给 $B=O(w)$。所以
$$
                           B=b_1w+b_2w^2+b_3w^3+b_4w^4 .    \tag{1578a}
$$
这里 $B$ 是局部计算的多项式，与矩形的短边长无关。
