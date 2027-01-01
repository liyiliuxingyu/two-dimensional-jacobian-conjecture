# 只在微分估计中扩张常数域

## G6939a　取去中心的逆根

下面独立给 G6935 的无限检验一个有限上界。设 $N\ge3$。在本节至 G6943 把微分常数域扩大为 $k=\overline K$，采用 $\partial_t$。在 $k(t)$ 上取分裂域。令
$$
        \widetilde y_i=y_i-b_0,\qquad
        L_0=\operatorname{span}_{k}\{\widetilde y_i:0\le i<N\},
             \quad h=\dim_k L_0 .
$$
全部逆根的平均是 $b_0$，故 $1\le h\le N-1$。这里 $L_0$ 是函数的向量空间，不是 G6931 的有理置换空间，不对它引用有理不可约性。

## G6939b　从每个实际出现的相位取一列

对 $a$ 模 $N$ 令
$$
       f_a=\frac1N\sum_i\zeta^{-ia}\widetilde y_i
          =\sum_{\substack{j\le1,\ j\ne0\\ j\equiv a\bmod N}} b_j z^j .
$$
非零列有互不相交的支撑，构成 $L_0$ 的一组基。$f_0=0$。把各非零列的最高指数记作 $j_a$，其中 $j_1=1$，其余皆负。这既列出无穷循环的特征值，也给出一组可用作 Wronskian 的函数。若 $h=1$，只有相位一，不可能有任何 $r>1,\ r\mid N$ 的非零倍频，故以下估计可设 $h\ge2$。
