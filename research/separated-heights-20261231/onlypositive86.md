# 用正次幂和得到一个短因子

## G5563a　只需要比较至 $n$ 次

对补齐后的 $w^k$ 取迹，$1\le k\le n$。由 G5560，迹与 $Q_k(T)$ 相差 $O(b^{4k-20z-5})$，其中 $\deg_T Q_k\le k$ 且 $[T^k]Q_k=p_k=\sum_{\alpha\in J_*}\alpha^k$。若 $p_k\ne0$，则 $Q_k$ 的实际次数就是 $k$。因 $n\le3z<2s$，可用 [G5257](../branch-moments-20261231/projection83.md)。这给出
$$
                         p_k=0\qquad(1\le k\le n,\ k\ne s).
$$
此处没有对负次幂和提出要求。

## G5563b　四次式的代入

将 $W^\mu(P(W)-P(1))$ 倒序并归一为常数项一，得到
$$
  D_0(x)=Q(x^s)-c_0 x^n,\qquad
  Q(y)=\sum_{r=0}^4(-1)^r\binom4r\frac n{n-rs}y^r,\quad c_0=Q(1)\ne0 .
$$
令 $M=\prod_{\alpha\in J_*}(1-\alpha x)$。则 $K=D_0/M$ 的次数为 $n$。由 $\log M=-\sum_{k\ge1}p_k x^k/k$，模 $x^{n+1}$，$M$ 及其逆仅可能含常数和 $s$ 次项。因 $n<2s,\ n\ne s$，所得等式为
$$
                        K=1+u x^s-c_0 x^n ,
$$
其中 $n<s$ 时 $u=0$。
