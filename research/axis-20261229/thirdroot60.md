# 一个能沿全部有限参数取迹的三次式

## G3428a　从此假定差值大于三

沿用 G3426–G3427 的 $W=3$ 单前缀，现在要求 $r>3$。由 G3402 及 $3\nmid n$，有 $n=1$ 或 $n\ge4$。记 $\rho=(n-1/r)/3$。取 [G3150](../projection-gap-20261228/inversejet57.md) 中由 $F$ 直接开根得到的两个系数，改记为 $C_1,C_2$。置
$$
        W_0=H^3 N+H^2 C_1+H C_2,\qquad
        W_*(T)=T^3+T^2 C_1(0)+T C_2(0).
$$
由 G3404 的次数比较，$\deg C_i\le\lfloor(3-i)n/3\rfloor$。这两式只用 [G3150](../projection-gap-20261228/inversejet57.md)，亦适用于 $n=1$。

$W_0$ 在 [G3139](../projection-gap-20261228/finitecompletion57.md) 的完整有限正规曲面 $\mathcal X$ 上正则。确实，$H^ju^i=s^jg^{Rj-i}$ 在各项均有 $0\le i\le Rj$，故在无穷商图中由 [G3138](../projection-gap-20261228/quotientchart57.md) 正则。负标记处 $v=1/H$ 一阶，且 $N+v C_1+v^2 C_2$ 由 [G3151](../projection-gap-20261228/traceshift57.md) 至少有三阶零。因此 $W_0$ 正则。在每条普通伴随的完备正规化上，$W_0$ 的极点只可能在 $T=\infty$ 之上。此处用了 $\mathcal X$ 在目标上的有限性，单说原平面中没有极点并不够。

## G3428b　远支上的准确极阶

给 $H^j u^i$ 的终式权为 $-r\rho j+ri$。这来自 $s=1/x$ 的极阶 $p$、$g$ 的零阶 $r$，故 $H=s g^R$ 的极阶为 $p-rR$。在 $W_0$ 中各项权至多一，恰有 $H^3u^n$ 权为一。事实上若另一项同权，则 $r\mid 3-j$，与 $r>3,\ 1\le j\le2$ 矛盾。各远支上终式自由变量非零，而 $b(T)$ 极阶为三。故
$$
                W_0=\theta_i z^3+O(z^2),\qquad \theta_i\ne0
$$
在每一条远支成立。首值可在不同支间重复。
