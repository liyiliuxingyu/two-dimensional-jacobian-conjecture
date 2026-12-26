# 两个素数方向的切片差

## G1932a　一元问题与本卷的第一个结论

取正整数 $m,l$，令 $D=m+l$，$1\le s<D$。沿用 [G1903](../terminal-pairs-20261223/shortprefix47.md) 的参数集 $\Theta(m,l,s)$。也就是要求同一参数 $\theta\in\mathbb C$ 有两组多项式解，次数分别为 $m,l$，满足
$$
 \begin{gathered}
          FG'-\theta F'G=(m\theta-l)t^{D-1},\\
          F(0)=G(0)=1,\qquad [t^D]FG=-1,\\
          F_+\ne F_-,\qquad t^{s+1}\mid F_+-F_- .
 \end{gathered}
$$
本卷首先证明，若
$$
        D=pqP,\quad7\le p<q<P<pq,\qquad q\le s<D,             \tag{1932}
$$
其中三因子为素数，则 $\Theta(m,l,s)$ 有限的充要条件为 $\gcd(m,D)\le s$。限制 $P<pq$ 在以下证明中有具体作用，不能一开始就删去。

## G1932b　需要处理的输入

必要性由 [G1908b](../terminal-pairs-20261223/whole47.md) 和 G1909a 的整族构造。充分性在 $s\ge P$ 时由 [G1917](../terminal-pairs-20261223/criterion47.md) 已知。

以下先允许 $P$ 在 $q$ 以上任意取值，记 $h=pq$，设 $q\le s<P$，$\gcd(m,D)\le s$，反设参数无限。由 [G1930](../terminal-pairs-20261223/otherperiod47.md)，在特殊参数 $-1$ 有两组不同的 $m$ 元子集，指标差最小周期为 $h$，前 $s$ 个幂和及其一阶变化相同。这里已用到前卷的二阶排除。又因 $P>s$，必有 $P\nmid m$。
