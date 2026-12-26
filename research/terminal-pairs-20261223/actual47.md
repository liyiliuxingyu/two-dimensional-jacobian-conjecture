# 只需初差最低次的一个不等式

## G1843a　初差与奇部

设 $\ell$ 为 $R=1$ 处以 $R-R^{-1}$ 展开的首次非零奇次。令
$$
  \mathcal U_\pm=w^{Bq}U(X/w,w^{\mp1}),\qquad
  \mathcal V_\pm=w^{Bp}V(X/w,w^{\mp1}).
$$
由 [G1400](../heights-20261222/antisym41.md) 及 [G1406](../heights-20261222/initial41.md)，都是 $X,w^2$ 的多项式，且
$$
      \operatorname{ord}_w\Delta\mathcal U
             =\operatorname{ord}_w\Delta\mathcal V=2n.
$$
令 $D_0(X)=[w^{2n}]\Delta\mathcal U\ne0$，写 $n=ci+j,\ 0\le j<c$。由 [G1702](../odd-moments-20261222/order45.md)，
$$
 \begin{gathered}
      nL\ge c(\ell+1)\tau,\quad 1\le i\le q-1,\\
      (X+1)^{q-i}\mid D_0,\qquad
                  \deg D_0\le Bq-2n-\ell-1 .
 \end{gathered}                                                 \tag{1843}
$$

## G1843b　保留实际的最低幂

记 $\operatorname{ord}_{X=0}D_0=kq-b$。因 $X$ 与 $X+1$ 互素，(1843) 给
$$
           kq-b+q-i\le Bq-2n-\ell-1,\qquad
                b\ge ki+2j+\ell+1>ki .                        \tag{1843a}
$$
这里 $b$ 是由实际最低幂定义的数。只在 $C=2$ 的特定小区间中，前卷证明它一定等于 $\lfloor nd/\tau\rfloor$。下面允许二者不同，不要求初差中没有其他因子。
