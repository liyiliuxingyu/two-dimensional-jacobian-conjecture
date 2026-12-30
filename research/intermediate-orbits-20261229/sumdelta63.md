# 用所有底极轴给出整数上界

## G3714a　极轴贡献

由 [G244](../rulings-20261219/axis18.md)，$t$ 延成 $Z\to\mathbb P^1$，各 $T_i$ 映到点。记 $t(T_i)=\infty$ 的集合为 $I$，极阶为 $r_i$。在一般 $U$、$V=\infty$ 的点上，$t$ 不可能有极点。确实若极阶 $r>0$，$V$ 极阶为 $\beta>0$，则 $\omega$ 极阶 $\beta+1$。由 [G243](../rulings-20261219/hamilton18.md) 的外积估计有
$$
                   0\ge N\beta+(\deg P-N)r .
$$
矛盾。故一般 $U$ 纤维上 $t$ 的全部极点在 $T_i$，次数按本原参数相加。由 $U,V$ 关于 $v$ 的最高次外积为零，两首系数的相应幂成常数比，故另一坐标也有严格次数不等式。于是
$$
               N=pB,\quad\deg_v V=qB,\quad B=\sum_{i\in I}r_i k_i>0 .
$$
首系数分别为同一多项式 $P_0(t)$ 的 $p,q$ 次幂乘常数，记 $A=\deg P_0>B$。

## G3714b　不依赖那些极阶的大小

沿 $T_i$ 有 $\operatorname{ord}\omega=1$。对 $U$ 连用 $N$ 次 Hamilton 导数 $D_t=\partial_v$，每次带符号极阶最多增加 $r_i+2$，最后得到 $N!P(t)$。所以
$$
                  (A-B)r_i\le2B \quad(i\in I).
$$
分别乘 $k_i$ 相加，用第一节的等式消去 $B$，得
$$
                   0<A-B\le2\sum_{i\in I}k_i\le2K_* .       \tag{3714}
$$
尤其不需要预设极轴只有一条或各自的底极阶等于一。本组 $A,B$ 是纤维化次数，区别于 G3704 的常数以及最初的底圈置换。
