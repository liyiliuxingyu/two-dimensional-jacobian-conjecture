# 压缩后的恢复恒等式

## G7739a　按首式系数作卷积

对 $K=u,v$，令 $a(x)$ 分别为 $f,g$。把 [G7714](../six-layers-20270102/recovered113.md) 中的 $W_K$ 与右端修正项相加，取指数 $3K+3S-1-d-nt$ 的系数，得到
$$
    E_K(t)=\sum_{j\ge0}a_j
      \Big(n\big(K(t-j-q)-Lj\big) Z_{t-j}+K Y_{t-j}\Big).
$$
列范围之外的系数取零。括号中第一项来自
$$
   L(3K-nj)-K(3S-d-n(t-j))=n(K(t-j-q)-Lj).
$$
该式同时说明了 $q$ 的符号。第二项来自 [G7714](../six-layers-20270102/recovered113.md) 保留的非齐次项。

## G7739b　确定原分量的系数位置

利用 $3S-2=nN$，指数 $3K+3S-1-d-n(N+h)$ 等于 $3K+1-d-nh$。故 [G7714](../six-layers-20270102/recovered113.md) 要求
$$
       E_u(N+h)=L\gamma U^\sharp_h,\qquad
       E_v(N+h)=L\gamma V^\sharp_h .
$$
而 $0\le t<N$ 时的 $E_K(t)$ 属于需要消去的过高次数。先使用 $K=u$ 对应的部分确定 $Z$。
