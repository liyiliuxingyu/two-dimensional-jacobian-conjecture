# 把公共截断降到第二个素数

## G1998a　回到三个互异素因子

以下给出 G1956 的加强。保留 G1932 的一元方程和参数集合，证明
$$
 \boxed{\begin{gathered}
      D=m+l=pqP,\qquad 7\le p<q<P\text{ 为素数},\qquad
                     q\le s<D,\\
          |\Theta(m,l,s)|<\infty
                             \quad\Longleftrightarrow\quad
                              \gcd(m,D)\le s .
 \end{gathered}}                                               \tag{1998}
$$
G1941 已处理 $P<pq$。下文只需对 $P>h=pq$ 使用前 $q$ 行，因而不再需要 $s\ge(h+1)/2$。这部分在逻辑上独立于 G1944b–1955 的半长证明，仍采用 G1932b 对前卷的归约。先证明一条整数引理。

## G1998b　两个方向各取一行

令 $\{d,t\}=\{p,q\}$，$P>dt$ 为素数。可选
$$
 n=\lambda d,\qquad 1\le\lambda\le\lfloor q/d\rfloor
$$
使下述性质成立。遍取 $1\le u<dt$ 且 $t\mid j=n+P(dt-u),\ d\nmid u$。这 $d-1$ 个正分母 $u j$ 中，总有一个在某个素数处的阶严格大于其余所有分母。特别 $d=q$ 时用的是 $n=q$ 本身。

**选法。** 令 $a$ 是 $-n/P$ 模 $t$ 的最小正代表。在允许的 $\lambda$ 中使 $a$ 最大。因 $\lfloor q/d\rfloor<t$，这些剩余类互异，都非零，故 $a\ge\lfloor q/d\rfloor$。写 $\delta=a/t$。若 $d=q$，则 $\delta\ge1/(d-2)$。若 $d=p$，则 $\delta>1/(2d)$，因为 $\lfloor t/d\rfloor>t/(2d)$。
