# 最高次向下的齐次化

## G837a　把乘积条件配平

只考虑 (832a–b)。令 $\tau=1/b,\ S=\sigma\tau^2,\ \gamma=\tau^3$。在本节用 $B,C,E,R$ 分别代替原来的 $\tau B,\tau^2 C,\tau^4 E,\tau^2 R$。原来右端的两个 $x^2$ 来源要分开处理。置
$$
       g=-3B-\tau,\quad H=3B^2+2\tau B,\quad
                 K=-B^3-\tau B^2+\gamma x^2 .
$$
现在三式的左端形式不变，右端为
$$
\begin{aligned}
 D_1&=g^2+2H+S x,\\
 D_2&=H^2+SxH+\tau\gamma x^2+g(2K-SxB),\\
 D_3&=K^2-SxBK+\tau\gamma x^2 B^2 .
\end{aligned}                                                 \tag{837}
$$
这里的 $\tau\gamma=\tau^4$ 来自 $c_1c_2=1$。下面放宽条件，允许 $\gamma$ 独立，但保留 G836 给出的
$$
                   \tau[x^2]C=5\gamma,\qquad \tau\gamma\ne0 .
                                                               \tag{837a}
$$
因此即使放宽后的方程无解，也足以排除原解。

## G837b　降次量

令
$$
                B=x^n+\sum_{j=1}^{n-2}u_j x^{n-j}-\tau/2 .
$$
赋 $u_j,\tau,S,\gamma$ 权 $j,n,2n-1,3n-2$。给 $x$ 权一，则 $B,g$ 为权 $n$，$H,K$ 为权 $2n,3n$。特别 $D_i$ 为权 $2in$。令 $C,R$ 为权 $2n$，$E$ 为权 $4n$，于是每式从最高次下降 $j$ 的系数权恰为 $j$。这里 (837a) 权相合，而原来的 $\gamma=\tau^3$ 权不合。这说明为何做这一放宽。
