# 一个与重根大小无关的小除数

## G890a　先按旋转排序

用 $m,n$ 表示重排后的 $q,p$，使得 $d\mid n,\ d\mid km-1$。如 G864，前一个目标的终点首式在零位有单根，后一个在零位非零。令
$$
                        C=nL/d,\qquad A=c-1-C .
$$
因 $mL=Ad-\tau>0$，有 $A\ge1$；又 $C\ge1,\ L\mid C$。由 (889a)
$$
 \boxed{\quad
      m=Au-1+\frac{(kA-c)r}L,\qquad n=Cu+\frac{kCr}L .
    \quad}                                                     \tag{890}
$$
这里当 $u=1$ 时先用 $k=c-1$，即 $(kA-c)=k(A-1)-1$。因 $A=1$ 将给 $m\le0$，所以 $A\ge2$。**注意本章的 $A$ 比 G864 的同名字母多一。** 两式的 $C$ 相同。

## G890b　限制分子

$\gcd(L,r)=1$ 给 $L\mid kA-c$，代入 $k=cu-1,\ c=A+C+1$ 得
$$
                  \boxed{\quad L\mid uA(A+1)-2A-1 .\quad}   \tag{890a}
$$
对 $u\ge2$ 右侧正。对 $u=1$ 令 $a=A-1$，则 $a\ge1$，(890a) 化为
$$
        L\mid a^2+a-1,\qquad
        m=a+(ka-1)r/L,\qquad n=C+kCr/L,\quad C=k-1-a .
$$
因此即使不固定 $k$，固定 $u,A$ 之后也只有有限多个可能的 $L$。这不是对 $p,q$ 的有限性结论。
