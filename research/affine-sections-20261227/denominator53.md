# 分母中的最高 P 次幂

## G2532a　先取迹

对 $j=0$，$P^2\mid k_0$ 且 $K+1-k_0\equiv1\bmod P$。当 $j\ne0$，则 $P$ 在 $k_j$ 中恰出现一次。故
$$
           v_P(D_0)\le-2,\qquad v_P(D_j)=-1\quad(j\ne0).
$$
因此所有 $e\ne0$ 的 $C_e$ 关于 $\mathbb Q(\alpha,\beta)/\mathbb Q(\beta)$ 有同一个非零迹
$$
                  (P-1)D_0-\sum_{j\ne0}D_j .
$$
取 (2531) 的迹得到 $\sum_h U_h=0$。由 $\beta$ 的极小多项式，$Q$ 个列指标 $y$ 在全部 $X_h$ 中出现次数相同。因而
$$
                Q\mid\sum_h |X_h|,\qquad Q\mid b .
$$
第二式用 $b=|S|$，每个 $X$ 格的大小是 $P|X_h|$，其余格的大小均为 $Q$ 的倍数。于是 $Q\mid a$ 也成立。

## G2532b　在两图参数中

$K=Nn+1$ 是奇数，因 $d n(n+1)+2n$ 为偶数。采用 $a=mi,\ b=mj-1$ 的次序，$g=\gcd(a,b)\le n$ 且 $n^2<K$。若 $Q\mid b$，则
$$
                         Q\le n<P\sqrt Q ,
$$
所以 $Q<P^2$。因此 $Q\nmid b$ 或 $Q\ge P^2$ 时，(2531) 已经矛盾，无须检验矩阵。这里只讨论有无穷多个参数的反设。
