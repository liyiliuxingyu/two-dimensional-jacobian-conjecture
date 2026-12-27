# 不求逐层次数也可算出上界

## G2612a　两列交错乘积

令
$$
       Q_i=\prod_{j<i}R'_j\prod_{k>i}R_k,\qquad 1\le i\le h .
$$
由 $Q_i R'_i=Q_{i+1}R_{i+1}$，有 $Q_i/H_i=Q_h/H_h=C$。于是
$$
           C=\gcd_i Q_i,\qquad H_i=Q_i/C .                     \tag{2612}
$$
对给定的同高度和 $J$，从 G2606b 的 $D_i,M_i,w_i$ 可直接算出 $C$。

## G2612b　何时必然同步

有以下等价式
$$
            C=1 \quad\Longleftrightarrow\quad
           \gcd(R'_j,R_k)=1\quad(1\le j<k\le h).
$$
若一个素数同时整除某对 $R'_j,R_k$，当 $i>j$ 时它整除 $Q_i$ 的第一部分，当 $i\le j$ 时整除第二部分。反之假设没有这种对，固定素数 $p$，取最大的 $k\ge2$ 使 $p\mid R_k$，若没有则取 $k=1$。此时 $p\nmid Q_k$，故不整除 $C$。

因此满足这些两两互素条件时，全部自然表示同步，进而由 G2583 在各公共循环层上同步。特别单次分裂永远满足。只检查相邻两层没有排除较早的 $R'_j$ 与更晚的 $R_k$ 共用一个素数。
