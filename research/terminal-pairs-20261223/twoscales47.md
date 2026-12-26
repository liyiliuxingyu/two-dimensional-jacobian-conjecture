# 一个只依赖两个实尺度的素数问题

## G1858a　给出完整量词

取奇数 $h>1$，所有素因子至少为七，$Q\mid h$ 为素数。设
$$
          b_0\mid h,\quad \gcd(d_0,b_0)=1,\quad
                     X=d_0/b_0>2 .
$$
下面证明，除有限多个 $(h,Q,d_0,b_0)$ 外，必有素数 $P$ 满足
$$
 \begin{gathered}
           \max(h,X)<P<Xh,\quad P\nmid d_0,\\
           0<\{P/X\}<1/2+1/X,\qquad
                     Q\nmid\lfloor P/X\rfloor .
 \end{gathered}                                                 \tag{1858}
$$
这比 (1856a) 所需略强，使用 (1856) 及 $n_0=Pb_0-d_0\lfloor P/X\rfloor$ 即可。因为 $d_0=b_0 X\le hX$，任何大于 $\max(h,X)$ 的素数中至多一个整除 $d_0$。

## G1858b　反设与分流

若有无限多个失败四元组，必可选取一列使 $\max(h,X)\to\infty$。因为若二者均有界，则 $Q,b_0,d_0$ 都有界。若 $X\ge h$ 在一子列上成立，则 $X\to\infty$。在 $(X,5X/4)$ 中按素数定理有数目趋于无穷的素数。商为一，余数合适，且 $h\ge7$，删去至多一个素数即矛盾。

因此只需看 $2<X<h,\ h\to\infty$。设 $\alpha_h=1/X\to\alpha\in[0,1/2]$，取 $t_h=1/2+\alpha_h\to t$。可取子列使 $Q$ 固定或趋于无穷。以下要求 $P/h$ 落在 $(1,1/\alpha)$ 的某个固定紧子区间内，$\alpha=0$ 时右端理解为无穷。这样总有 $P>\max(h,X)$，充分大时也有 $P<Xh$。
