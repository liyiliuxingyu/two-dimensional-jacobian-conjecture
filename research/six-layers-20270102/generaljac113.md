# 任意正参数的单层雅可比算子

## G7712a　恢复一般记号

取 [G7628](../edge-reduction-20270102/compressed112.md) 的整数 $k\ge3,a_0\ge1$。记
$$
 \begin{gathered}
  m=3k-1,\quad b=3k-4,\quad N=m+b,\quad n=3a_0+1,\\
  u=k+a_0m,\quad v=k-1+a_0b,\quad S=u+v .
 \end{gathered}
$$
有 $3u=1+nm,\ 3v=1+nb,\ 3S=2+nN$。此处 $b$ 是次数。设 $A,D$ 是首一的 $p$ 多项式，次数为 $3u,3v$，指数全为正且模 $n$ 余一，满足
$$
                        u A D'-v A'D=\gamma p,\qquad\gamma\ne0.
$$

## G7712b　允许的层与系数域

先固定 $1\le i<v$，令 $L=S-i$。在特征零域中论证，或在特征素数 $\ell>N$ 且 $uvnL\ne0$ 的域中论证。$U,V$ 分别取次数不超过 $3u,3v$ 的多项式，指数均为正且同余于 $1-3i$ 模 $n$。

这个支撑来自 $X=w^u p,s=w^{-n}$ 时两目标的第 $i$ 层。因为 $3u\equiv1\bmod n$，$uh-nj=K-i$ 等价于相应同余及 $j=(uh+i-K)/n$，其中 $K=u,v$。对正指数 $h$，$j$ 自动非负。
