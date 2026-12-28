# 短截断与平方因子

## G2099a　截断长度可以降到一

继续 [G1932](../slice-differences-20261226/input48.md) 的一元问题。取正整数 $m,l$，$D=m+l$，$1\le s<D$。记 $\Theta(m,l,s)$ 为有两组次数为 $m,l$ 的解满足下列条件的复参数 $\theta$ 的集合。
$$
 \begin{gathered}
   FG'-\theta F'G=(m\theta-l)t^{D-1},\quad
   F(0)=G(0)=1,\quad [t^D]FG=-1,\\
                 F_+\ne F_-,\qquad t^{s+1}\mid F_+-F_- .
 \end{gathered}
$$
对任意固定素数 $p\ge7$，全部充分大的素数 $P$，有
$$
      \boxed{\quad D=p^2P\quad\Longrightarrow\quad
        \big(|\Theta(m,l,s)|<\infty\ \Longleftrightarrow\
                                  \gcd(m,D)\le s\big).\quad}  \tag{2099}
$$
充分大的起点只依赖 $p$。上一卷 [G2006c](../slice-differences-20261226/lastrow48.md) 已有 $s\ge p$ 的结果，故此处只需增加 $1\le s<p$。

## G2099b　显式的充分条件

以下记 $h=p^2,\ \Lambda=\operatorname{lcm}(1,\ldots,h-1)$。足够要求
$$
 \begin{gathered}
         P>8p^5 h^2\Lambda^3 ,\\
    D/2<T<D,\qquad\gcd(1-T,D)=p\quad\text{对某个素数 }T .
 \end{gathered}                                                \tag{2099a}
$$
第二条对充分大 $P$ 成立。按 [G2013a](../slice-differences-20261226/primes48.md) 用固定模数 $h$ 的等差数列素数定理，取 $T\equiv1+p\bmod h$，再删除模 $P$ 为一的有界个候选即可。不需要变模数的特征和估计。

必要性取 [G1908b](../terminal-pairs-20261223/whole47.md)、G1909a。下文假定 $s<p,\ \gcd(m,D)\le s$，于是 $p,P$ 都不整除 $m$。反设有无限多个参数。
