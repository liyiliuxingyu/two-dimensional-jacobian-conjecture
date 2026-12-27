# 两个根的比值被迫有理

## G876a　在同一条曲线上分配零点

令 $Q(f)=V_0(0,f)$，这里第一个坐标为 $T$。在 (866a) 上取 $T=0$，由 (875a) 得
$$
                        P Q'=C D^{k-2} .                     \tag{876}
$$
设 $D=-a(f-\eta)(f-\zeta)$，$\eta\zeta\ne0$。两根不同，否则 $[f^k]D^{k-1}$ 是非零常数乘 $\binom{2k-2}k\eta^{k-2}$，违反 (868a)。于是
$$
                P=(f-\eta)^i(f-\zeta)^j,\qquad
          1\le i,j\le k-2,\quad i+j=k-1 .
$$
上界来自 (876)，下界由和式得出。特别 $\deg Q=k-2$。

## G876b　比较两张图给出的同一个数

由 G875b 及 $\eta+\zeta=-b/a$，
$$
                 -i\eta-j\zeta=p_1=\eta+\zeta .
$$
所以
$$
             \frac{\eta}{\zeta}=-\frac{j+1}{i+1} .           \tag{876a}
$$
这里得到的是非零负有理数。没有预先对 $a,b,c$ 取实数条件。

再取 $n=k-1$，从 (868a) 展开 $[f^{n+1}](f-\eta)^n(f-\zeta)^n$ 并除去非零常数，得到
$$
           \sum_{l=0}^{n-1}\binom nl\binom n{l+1}
                                    (\eta/\zeta)^l=0 .      \tag{876b}
$$
这一求和与两根的分配 $i,j$ 无关。需要先将系数化成本原形式，才能有效限制有理根。
