# 一阶方程迫使截面成为单项式

## G1187a　把开根系数放回留数

沿 G1186，取 $\epsilon=1/c$，利用平移不改变负一次系数，(1186) 给出
$$
    J_{u+1}=H^{u+1}
         +\frac{F}{c_{u+1}}
           \left(\epsilon(\epsilon-1)B\lambda H+\epsilon T\right).
                                                               \tag{1187}
$$
因 $2u>u+1$，降 $u$ 次的项至多用一次，其余只可能取降一次项。由 $H^u(b)=F'(b)L(b)$ 有 $H^u=F'L+\sigma F$，$\sigma$ 为常数。同时 (1185) 给
$$
             J_{u+1}=F'LH-\epsilon F(LH)' .
$$
相减得 $T$ 总是 $LH'$ 和 $H$ 的常系数线性组合，且 $LH'$ 的系数为 $-c_{u+1}\ne0$。

## G1187b　比例关系不可能

若 $T$ 是 $H$ 的常数倍，便有 $LH'=\omega H$。当 $L$ 为常数，非零多项式 $H$ 只能是常数。这与 $H^u=F'L+\sigma F$ 的次数矛盾。若 $L$ 非常数，把其根移到零使 $L=\ell t$。由系数比较，$H$ 只能含一个幂次。因 $F(0)\ne0$，$F$ 至少含常数和最高次两项。算子 $\ell t\partial_t+\sigma$ 至多杀掉一个幂次，由 $H^u=(\ell t\partial_t+\sigma)F$ 知 $F$ 恰有常数及最高次项。

这使 $\Gamma$ 有 $M$ 阶旋转。由 [G911](../single-20261221/symmetry35.md) 须有 $M\mid h+1$，与 $M>h+1$ 矛盾。所以 $T$ 与 $H$ 线性无关，特别 $T\ne0$。
