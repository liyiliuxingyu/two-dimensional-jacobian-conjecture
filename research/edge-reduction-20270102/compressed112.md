# 不展开指数公差的首边方程

## G7628a　回到固定长度

对 [G7568](edgesubst112.md) 的全体参数，记
$$
             m=3k-1,\quad b=3k-4,\quad N=m+b=6k-5 ,
             \quad u=k+a_0m,\quad v=k-1+a_0 b .
$$
此处 $b$ 是第二个次数，$N$ 是压缩后两组根数的总和。$v m-u b=1$。取 $T=X^{u-v}s^u$，把 [G7568](edgesubst112.md) 的两个原序多项式各除以首系数，记为 $\phi(T),\psi(T)$，它们首一且次数为 $m,b$。

在 [G7465](../mixed-primitives-20270102/tilting110.md) 的等式中约去常数因子，所得条件是
$$
        \phi\psi+T(u\phi\psi'-v\phi'\psi)=\delta\in\mathbb C^\times .
$$
其中 $\delta=\phi(0)\psi(0)$。即使 $a_0$ 增大，两个一元式的次数也不变。

## G7628b　明确计数的对象

只数满足本章等式的有序多项式对。若对某个 $\tau\ne0$ 同时作
$$
       \phi(T)\mapsto\tau^m\phi(T/\tau),\qquad
       \psi(T)\mapsto\tau^b\psi(T/\tau),
$$
将所得两对视为同一类。$\delta$ 相应乘以 $\tau^N$。没有固定它的数值。本节不数二维映射，亦未说明每对首式可以通过下一层次的方程。
