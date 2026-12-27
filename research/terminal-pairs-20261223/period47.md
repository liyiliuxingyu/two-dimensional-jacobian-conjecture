# 剩下的有限组不能任意放大

## G1861a　幂和消失迫使周期

仍采用 G1850、G1856。对 $C_0$ 的所有频率 $j\bmod D$，若 $S_j\ne0$，由分圆共轭性得
$$
         \gcd(j,D)\ge\nu,\qquad
           \operatorname{ord}(\xi^j)=D/\gcd(j,D)\le D/\nu=hX .
$$
这里 $\xi$ 为本原 $D$ 次根，零频率也包括在内。令
$$
                   M=\operatorname{lcm}\{d:d\mid D,\ d\le hX\}.
$$
则 $M\mid D$，$h\mid M$。由反演式
$$
       \mathbf1_{C_0}(\xi^i)=\frac1D\sum_{j\bmod D}S_j\xi^{-ij}
$$
可知指标函数关于 $i$ 具有周期 $M$。所以 $D/M\mid R$。又 $h\mid M$ 给 $D/M\mid D/h=g$，故
$$
                  \boxed{\quad D/\gcd(D,m)\mid M .\quad}     \tag{1861}
$$
这一论证同时使用了公共部分和交换部分的周期。

## G1861b　把有限个有理尺度变成绝对界

如果 $D$ 的素因子均至少为七，G1858 适用于每一个 $h$。假设 $m\nmid D$ 且参数集无限。由 G1857，(1858) 中的任何素数都不可能出现。于是 $(h,Q,d_0,b_0)$ 属于一个与 $D,m,l,s$ 无关的有限集合。因此 $hX$ 只有有限种可能，$M$ 整除 $1,\ldots,\lfloor hX\rfloor$ 的最小公倍数。由 (1861)，$D/\gcd(D,m)$ 有绝对上界。

在这一步，先固定 $(h,Q,d_0,b_0)$ 并不足以固定 $D$，因为 $a_0$ 还可变化。必须补上这个周期论证。
