# 一个被禁止的剩余类区间

## G1947a　没有第三个分母时

假设 $e_n\ge h$。则没有任何 $q^2\mid j$ 的项。对 $q\mid j,\ p\nmid j$ 的项，有 $C_j=q\sum_x A_x\alpha^{jx}$，足以消去这一次 $q$。所以乘过 $nq$ 后只有 (1946) 两项可能非零。

令 $R_x=\sum_z d(x,z)$。第二项有 $S(Pq w_n)=\sum_x R_x\alpha^{nx}$。这个元素不属于 $q\mathbb Z[\alpha]$，否则第一项也须为零，而 $S(n)$ 在整数基中有非零的系数，其绝对值不超过四，且 $q\nmid C_0$。

## G1947b　在剩余环中把一个根送到一

在 (1946) 两项和为零的等式中，作
$$
       \mathbb Z[\alpha,\beta]/q\longrightarrow
                     \mathbb Z[\alpha]/q,\qquad \beta\longmapsto1 .
$$
由 $\Phi_q(1)=q$ 及独立整数基，这个代入有意义。两个 $S$ 因子都变成上面非零的行和变换，两个 $C$ 因子都变成 $-pb$，因为 $C_0=qr-pb$。故标量 $1/L_n+1/w_n$ 在素域中为零。这里只有素域标量在作用，无须剩余环是域。

又 $-q<L_n<0$，$1\le w_n<p$，所以 $L_n=-w_n$。得到 $e_n=v_n+q w_n<2h$。由二者在模 $p$ 下的定义可知 $p\mid e_n$。归纳为一条必要条件，
$$
 \boxed{\quad 1\le n\le s,\ \gcd(n,h)=1,\ e_n\ge h
                 \quad\Longrightarrow\quad e_n<2h,\ p\mid e_n .\quad}    \tag{1947}
$$
