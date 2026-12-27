# 把四支的例子推到任意次数

## G2051a　带两个互素权的逐阶公式

取 $F=z^n,\ G=v^n$，目标为 $(t^p,t^q)$，其中 $2\le p<q,\ \gcd(p,q)=1$。取整数 $\alpha,\beta$ 满足 $q\alpha-p\beta=1$，$\zeta$ 为本原 $n$ 次单位根。拉回有 $n$ 支，参数为
$$
       z=\zeta^{\alpha j}s^p,\quad v=\zeta^{\beta j}s^q,
             \quad t=s^n,\qquad j\in\mathbb Z/n.
$$
原平面的第 $j$ 因子为 $z^q-\zeta^j v^p$。对 $E$ 中的 $k$ 条支，G2050 的公式只须将字符改为
$$
   \Omega_l=\{\alpha a+\beta b\bmod n:0\le a,b<n,\
                pa+qb\le l,\quad pa+qb\equiv l\bmod n\}.
$$
从 $l\ge(p+q)(n-1)$ 起必为全集，因为两行 $(p,q),(\alpha,\beta)$ 构成行列式为 $-1$ 的矩阵。不同的合格数对给不同字符。平面正规化余长为
$$
     \delta_E=k(p-1)(q-1)/2+pq\binom k2 .
$$
单支公式由 $v^p-z^q$ 的 Milnor 数给出，其余项由两两平面交长给出。于是
$$
          L(E)=nk(p-1)(q-1)-2\delta_E+2\delta'_E .
$$

## G2051b　一个总能取到的下界

固定 $k$，逐阶以 $\min(k,|\Omega_l|)$ 代替矩阵秩，得到 $\delta'_E$ 及 $L(E)$ 的下界。若 $E$ 是以某个模 $n$ 单位为公差的连续 $k$ 项，则每一阶都达到该秩。因为去掉行上的非零初始因子后矩阵即为各异点的 Vandermonde 矩阵，截取方阵即可。所以这些分组同时使 $L(E)$ 最小、$\tau(E,E^c)$ 最大。无须假设 $n$ 为素数。

本卷 groups49.py 把 $(p,q)=(2,3)$ 时 $2\le n\le9$ 的所有分组逐个复算。一边在闭纤维上用幂零乘法的秩，一边在图上用逐阶字符矩阵的秩，两种方法不互相借用中间结果。
