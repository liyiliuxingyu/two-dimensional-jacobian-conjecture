# 无有限主部的单临界点模型

## G6736a　原函数为一次的例外

设 $S$ 为空。G6732 给 $P\ne0$ 和 $\lambda\in\mathbb C[T]$。令 $Q'=P$，则 $(Q(A))'=1/\lambda$。若 $\lambda$ 为常数，$Q(A)$ 是一次多项式，所以 $Q,A$ 均一次且 $A$ 是多项式，$P$ 为非零常数。于是
$$
                 u=Pr,\qquad z=A(T)-r^a,\qquad
                          \mathbb C(z,u)=\mathbb C(T,w).
$$
这违反严格的中间域条件。对 G6728 的直接应用则需保留它。

## G6736b　余下模型

$\lambda$ 非常数时，G6708 至 G6709 的一元论证与 $a$ 无关。得
$$
 \begin{aligned}
    z&=b+cT^{-d}-r^a,\qquad
               u=p_0\int_0^r (z-b+s^a)^n ds,\\
    r&=-\frac{T^{(n+1)d+1}}{d p_0 c^{n+1}}(w-\beta),
                        \qquad n\ge0,\quad d\ge1 .
 \end{aligned}
$$
令 $N=an+1$。在固定 $z$ 时积分对 $r$ 次数为 $N$，且 $T^d=c/(z-b+r^a)$ 对 $z-b+r^a$ 的阶为负一，故域次数为 $Nd$。在严格中间域情形它必须大于一。直接应用时还要检查函数在 $T=0$ 的正则性。
