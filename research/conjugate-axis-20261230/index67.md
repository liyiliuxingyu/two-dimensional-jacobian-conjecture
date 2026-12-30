# 两种开根给同一个群阶

## G3994a　原图的 W

原图 $w=\deg_y W=n/q$。这是由 $W=h-c_*$ 以及 [G3878](../double-model-20261230/intrinsic65.md)、[G3880](../double-model-20261230/firstjet65.md) 的原低次目标多项式部分得到的。记 $L_W=[y^w]W$。有 $L=c_7 L_W^q$，于是
$$
                   P_V=c_7 P_W^q,\qquad P_W\in\mathbb C^\times .
$$
取 [G3955](../volume-form-20261230/prefix66.md) 的放大变量 $W^{1/w}$，指定 $\lambda^w=L_W$。以 $h_0$ 记第一个变系数 $c_I(t)$ 之前的公因数。由 [G3956](../volume-form-20261230/generator66.md)，$\gcd(h_0,I)=1$，$c_I(t)^{h_0}$ 为 $t$ 的一次分式。

## G3994b　直接求导

固定相容的代数根，$A\lambda(T)$ 为非零常数，因为它的 $w$ 次幂为 $P_W$。记 $K_0=[y^{I-1}]K$。从 $K=H K^\iota$ 以及 $rP_H=A T'$ 得
$$
     P_K=P_H A^{I-1}K_0(T)
         =\frac{w}{r}(A\lambda(T))^I
                         \frac{d}{d\xi}c_I(T).
$$
最后一步由 [G3957](../volume-form-20261230/mobius66.md)。G3991 说明左边是非零常数，所以 $c_I(T)$ 是 $\xi$ 的一次多项式。即使在代数扩域中，减去这个斜率乘 $\xi$ 的差导数为零，也只能是常数。

比较 $c_I(T)^{h_0}$ 作为 $\xi$ 的有理函数的次数，得到
$$
                  \boxed{ h_0=\ell,\qquad \gcd(\ell,I)=1. }
$$
$h_0$ 在本章按原图定义。其他商面换元需要重新检验 $P_W$ 的常数性。
