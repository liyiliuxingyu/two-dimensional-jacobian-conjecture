# 同一中心的判别式能降几次

## G3301a　首个非零修正项

假设 $i>j,\ k=N$，且 $\xi=\eta$ 或 $j=1$。平移使 $\xi=0$，则
$$
    H=t^i G(t),\quad 0\le\deg G\le j,\qquad
               b'c'=ij b_0 c_0 t^{N-2}.
$$
这里 $j=1$ 时只用了 $c'$ 为常数。若 $m=\deg H<N$，则 $\deg\mathcal E=m+N-2\ge 2N-2-j$，因 $H'^2$ 次数更小。

若 $m=N$，且 $\mathcal E$ 的最高项已消去，记 $H$ 的最高系数为 $\lambda$。于是 $N^2\lambda=4ij b_0c_0$。若 $H$ 不是单项式，取下一个非零项 $\mu t^{N-e}$，有 $1\le e\le j$。展开 $\mathcal E$ 在次数 $2N-2-e$ 上的系数，得
$$
                     N(N-2e)\lambda\mu\ne0 ,
$$
因为 $i>j$。若 $H$ 为单项式则 $\mathcal E=0$。所以非零的 $\mathcal E$ 次数至少为 $2N-2-j$。

## G3301b　排除同一中心的两个高次幂

设 $j\ge2$。若 $\mathcal E\ne0$，由 $s<(i-1)r$，两项 $2H'J,J^2$ 的次数都严格小于 $(2N-2-j)r$。代入 (3299a) 和 (3299b) 得
$$
               s\ge (N-2-j/2)r+2\ge(i-1)r+2 ,
$$
与 (3300a) 矛盾。若 $\mathcal E=0$，由 (3300b) 和 $s\ge h-r+2$ 得 $s\ge(N-3)r+4$，仍矛盾。

若 $j=1$，本节只得到 $\deg\mathcal E=2N-3$ 或 $\mathcal E=0$，其中已扣除 G3300a 处理的最高次非零情况。此时上述最后两个矛盾均不能直接使用。
