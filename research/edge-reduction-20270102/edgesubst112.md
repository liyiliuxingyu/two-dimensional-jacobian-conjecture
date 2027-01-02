# 从原权取一元边式

## G7568a　两组需要分开的参数

接 [G7567](../quadratic-edge-20270102/valuationnext111.md)。本卷先研究一个独立的一元多项式问题，再用于一高一低、$k=4,a_0=0$。沿用 [G7451](../mixed-primitives-20270102/xposweight110.md)、[G7458](../mixed-primitives-20270102/qtop110.md) 的原权，记
$$
 \begin{aligned}
   \mu&=3k-1,\qquad n=1+3a_0=u-v,\\
      u&=k+a_0\mu,\qquad v=k-1+a_0(\mu-3).
 \end{aligned}
$$
其中 $k\ge3,a_0\ge0$ 为整数，$u>v>1$。由 $u(\mu-3)+1=v\mu$ 有 $\gcd(u,v)=1$。先取 $c=1$，写正边为
$$
                   X f_0(T),\quad X s\, g_0(T),\qquad T=X^n s^u.
$$
这两个下标零标识原序多项式，不表示常数项。它们次数为 $\mu,\mu-3$。

## G7568b　先保留全部边项

令 $X=w^u p,\ s=w^{-n}$，此时 $T=p^n$。目标的最高 $w$ 次依次为 $u,v$，相应系数为 $p f_0(p^n),p g_0(p^n)$。由
$$
                   n\mu=3u-1,\qquad n(\mu-3)=3v-1
$$
可知这两个系数关于 $p$ 的次数为 $3u,3v$。原序多项式的首系数为 $(-1)^u,(-1)^v$。以下乘上这两个符号以得到首一式
$$
              A=(-1)^u p f_0(p^n),\qquad D=(-1)^v p g_0(p^n).
$$
仅在 $n=1$ 时，$w$ 正好是上一卷使用的 $z$。
