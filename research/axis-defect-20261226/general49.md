# 任意素数幂与一个充分大的素数

## G2108a　一次截断的推广

取固定的素数 $p\ge7$ 及固定整数 $e\ge1$，置 $h=p^e$。则对于全部充分大的素数 $P$ 和所有 $m,l,s$，有
$$
 \boxed{\quad D=m+l=hP,\quad 1\le s<D
     \ \Longrightarrow\
    \big(|\Theta(m,l,s)|<\infty\ \Longleftrightarrow\
                                     \gcd(m,D)\le s\big).\quad}  \tag{2108}
$$
这个表述不要求 $p$ 或 $P$ 与 $m$ 互素。以下会重新证明平方的情形，给出 G2107 之外的一种二阶排除。

令 $\Lambda(h)=\operatorname{lcm}(1,\ldots,h-1)$。可采用以下充分条件。
$$
 \begin{gathered}
       P>8h^6\Lambda(h)^3,\\
       2\le f\le e,\quad 1\le a\le f
          \ \Longrightarrow\ \exists\text{ 素数 }T,\
       p^fP/2<T<p^fP,\quad \gcd(T-1,p^fP)=p^a .
 \end{gathered}                                                \tag{2108a}
$$
由固定模数的等差数列素数定理，这些条件最终成立。各行分别取模 $p^f$ 为 $1+p^a$ 的类，去掉模 $P$ 为一者，条件只有有限多行。

## G2108b　完整解析解的下降

必要性同 G2099。以下反设 $\gcd(m,D)\le s$ 且参数无限。沿用 G2100a 的特殊化，改用 $\alpha^x\beta^y$，$x\bmod h,\ y\bmod P$，$\alpha,\beta$ 的阶为 $h,P$。对 $e$ 归纳，$e=1$ 用 [G1917](../terminal-pairs-20261223/criterion47.md)。

若两个子集都是 $\mu_b$ 陪集的并，$b=p$ 或 $P$，则 $b\mid m$。把 $t$ 换成 $\omega t$，$\omega^b=1$，方程不变，特殊化处的两组解各自不变。由 [G1909a](../terminal-pairs-20261223/lift47.md) 的隐函数唯一性，邻域内每组解的两多项式均只含 $t^b$。共同截断条件在该邻域恒等，由 G1922b。于是下降到总次数 $D/b$、截断 $\lfloor s/b\rfloor$ 仍有无限多个参数，且 $\gcd(m/b,D/b)\le\lfloor s/b\rfloor$。若 $b=p$ 用归纳，若 $b=P$ 用 G1917 的素数幂结论，均矛盾。
