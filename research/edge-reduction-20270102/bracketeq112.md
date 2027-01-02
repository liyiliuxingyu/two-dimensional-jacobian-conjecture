# 微分等式中的整数因子

## G7569a　用一元导数计算

由 [G7465](../mixed-primitives-20270102/tilting110.md)，有
$$
              f_0 g_0+u T f_0 g_0'-v T f_0'g_0=-c_*,
                               \qquad c_*\ne0 .
$$
代入 [G7568](edgesubst112.md) 的首一式，记 $S=u+v$，关于 $p$ 求导得
$$
 \begin{aligned}
     u A D'-v A'D
        &=(-1)^S p\big((u-v)f_0g_0
                    +nT(u f_0g_0'-v f_0'g_0)\big)\\
        &=\gamma p,\qquad \gamma=(-1)^{S+1}n c_* .
 \end{aligned}
$$
这一步须保留 $n$。若 $a_0>0$，把 $T$ 当成 $p$ 直接求导会改变右边的常数。

## G7569b　从二形式再算一次

由 $X=w^u p,\ s=w^{-n}$，
$$
 dX\wedge ds=n w^{u-n-1}\,dw\wedge dp .
$$
故 $-c_* X\,dX\wedge ds=-n c_* w^{S-1}p\,dw\wedge dp$。左边从两个最高层相乘得到 $(-1)^S(uAD'-v A'D) w^{S-1}$，再次得到上式。

在 $p=0$，$A,D$ 都有单零。若 $a=[p]A,\ d=[p]D$，则 $\gamma=(u-v)ad$。这个乘积会控制伸缩后两项能否同时保持非零。
