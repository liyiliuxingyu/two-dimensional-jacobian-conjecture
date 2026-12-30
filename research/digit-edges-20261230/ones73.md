# 只看个位就能估计全部非主项

## G4470a　把每个整块对准同一余类

以下设 $\sigma$ 为 G4463 中分母含 $\pi$ 的边权。简记
$$
  c=c_0,\quad d=\delta_0,\quad h=g+d,\quad m=M-c,\quad
     \mu=1-h\sigma,\qquad
       0<\sigma\le\frac{\pi+1}{\pi(\pi-1)} .
$$
因此 $\mu>0$，因为 $(\pi+1)^2<2\pi(\pi-1)$ 对 $\pi\ge5$ 成立。记
$$
       F_j=\sum_{k\bmod\pi=j} r_k(u) Z^{M-k},\qquad X=F_c
$$
并在 $G$ 一侧取 $G_j,Y=G_c$。$I(X)=I(F)$。每块以 $k_*=l\pi+c$ 为参考，最后一块也含此下标，由 G4463b。

## G4470b　比参考项多出的权

若 $k=k_*-a,\ 1\le a\le c$，则两项系数的阶相同。因为 $k_* \bmod\pi=c$，$(n-2k_*)\bmod\pi=d$，且 $d+2a\le\pi-1$。相对权增加 $a\sigma$。

若 $k=k_*+a,\ 1\le a\le\pi-1-c$ 且 $k\le M$，在阶乘比中 $k_*!/k!$ 是单位。$n-2k_*$ 向下连续 $2a$ 项中至少遇到一个 $\pi$ 的倍数。当 $a>h$ 时至少遇到两个，因 $2a-1\ge d+\pi$。故相对权至少为
$$
       1-a\sigma\quad(a\le h),\qquad
       2-a\sigma\quad(a>h).
$$
除 $a=h$ 外，此处均严格大于 $\sigma$。用到了 $h\sigma<1$ 和 $\pi\sigma<2$。
