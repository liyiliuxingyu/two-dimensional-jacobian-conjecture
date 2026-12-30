# 按素数幂分组求精确权

## G4435a　指数分块

记 $D=(P-1)/(\pi-1)$，第 $k$ 项的权为 $\nu(r_k)-kD/P$。写 $k=lP+t,\ 0\le t<P$。若 $t=0$，权为零，因 $n=2cP+\epsilon<\pi P$，阶乘中整块贡献恰为 $lD$。若 $t>0$，则
$$
                \nu\binom Mk=b-\nu(t).
$$
由 $\binom Mk=(M/k)\binom{M-1}{k-1}$，后一个二项系数为单位。确实模 $\pi$ 时 $(1+X)^{M-1}=(1+X^P)^{c-1}(1+X)^{P-1}$，两因子的相应系数均非零且分块唯一。

## G4435b　额外的一次计数

对 $1\le j\le b$，在 $i=1,\ldots,k$ 中 $\pi^j$ 整除 $2(C+M-i)$ 的条件是
$$
              i\equiv(\pi^j+1)/2+\epsilon\pmod{\pi^j}.
$$
因此相对于 $\nu(k!)$，$\nu((C+M-k)_k)$ 多出的次数为
$$
        J(t)=\#\{j:1\le j\le b,\quad
             t\bmod\pi^j\ge(\pi^j+1)/2+\epsilon\}.
$$
更高次幂没有贡献，因为 $2M+1<\pi P$。用 $s_\pi(t)$ 表示数位和，从 $\nu(k!)=(k-s_\pi(k))/(\pi-1)$ 得到只依赖 $t$ 的权
$$
          w_t=b-\nu(t)+J(t)-\frac{s_\pi(t)-t/P}{\pi-1},
                             \qquad 0<t<P .
$$
