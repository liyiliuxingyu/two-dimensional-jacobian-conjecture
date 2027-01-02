# 正边上的两个一元多项式

## G7458a　遍历边上的格点

对 $F$，[G7451](xposweight110.md) 的等号为 $u(i-1)=nj$，由 $\gcd(u,n)=1$ 得 $i=1+nm,\ j=um$，$m\ge0$。对 $G$，等号为 $u(i-1)=n(j-1)$，得 $i=1+nm,\ j=1+um$。因 $u>1$，后式中 $m$ 也不能为负。令 $T_1=X^n s^u$，边上两式分别为
$$
                         X f(T_1),\qquad Xs\,g(T_1) .
$$
由 [G7450](xdegrees110.md)、[G7451](xposweight110.md) 的首尾系数，
$$
 \begin{array}{lll}
    \deg f=\mu,& f(0)=f_1,& [T_1^\mu]f=(-c)^u,\\
    \deg g=\mu-3,&g(0)=g_1,&[T_1^{\mu-3}]g=(-c)^v .
 \end{array}
$$
用了 $n(\mu-3)=3v-1$ 和 $u(\mu-3)+1=v\mu$。

## G7458b　参数为零时全部贡献最高横次

若 $a_0=0$，则 $n=1,u=k,v=k-1$。[G7457](qdegree110.md) 的 $p=b'$ 正好等价于在正边上。故
$$
           [z^k] F=q f(q),\qquad [z^{k-1}]G=q g(q).
$$
若 $a_0>0$，最高横次只保留 $(-c)^u q^{3u}$ 与 $(-c)^v q^{3v}$。这两种首系数在 $q=0$ 都消失，但消失重数完全不同。
