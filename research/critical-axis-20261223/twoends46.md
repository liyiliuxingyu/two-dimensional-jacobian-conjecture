# 同一个差多项式的两个系数

## G1789a　先用轴上的导数界

由 [G1702](../odd-moments-20261222/order45.md)、[G1704b](../odd-moments-20261222/bound45.md)，取 $j=e-1=S$，有
$$
        2B\le a,\qquad
        (2S-1)(a+2)\le B\{4(S-1)+p\}=B(5S-8).
$$
特别 $a<5B/2$，故 $\lfloor a/B\rfloor=2$ 且 $4k-a>0$。在两端取 $X$ 的根组，[G1402](../heights-20261222/divisors41.md) 给出的因子分别为
$$
                      X^{4k-a},\qquad (X+1)^2 .
$$
另一方面 [G1401b](../heights-20261222/firstmoment41.md) 给出 $\deg D_a\le4B-a-2=4k-a+2$。因此
$$
                    D_a=\gamma X^{4k-a}(X+1)^2,\qquad
                                    \gamma\ne0 .               \tag{1789}
$$

## G1789b　这两个系数取自哪一层

用 $\varepsilon=+,-$ 分别取 $s=R,1/R$，在 $s=\infty$ 写
$$
  U=P_\varepsilon(x)s^4+B_\varepsilon(x)s^3+O(s^2),\qquad
  V=Q_\varepsilon(x)s^p+T_\varepsilon(x)s^{p-1}+O(s^{p-2}).
$$
下文 $P_\varepsilon(x)$ 是一元端点首式。记 $\Delta$ 为正端减负端。比较 (1789) 的最低两幂得到
$$
 \begin{aligned}
       \Delta P &= \gamma x^{4k-a}+\text{低次项},\\
       \Delta B &= 2\gamma x^{4k+1-a}+\text{低次项}.
 \end{aligned}                                                  \tag{1789a}
$$
确实 $x^i s^j$ 产生 $X^i w^{N-i-j}$。较高的 $x$ 次会在 $a$ 以前产生差，故均已消去。
