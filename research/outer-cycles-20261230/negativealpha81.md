# 平方根展开允许负的二项指数

## G5162a　先去掉不随变量变化的项

仍在 G5156 的范围内，$\theta=\mu/2$ 满足 $0<\theta<2s,\ \theta\ne s$。给定首项为 $T^s$ 的整数 Laurent 级数 $Q(T)$。若它与某个 $b$ 多项式相差 $O(b^D)$，可先从二者减去 $[T^0]Q$。令 $k$ 为剩下的首个低项的下降量与 $\theta$ 的较小者，没有低项时取 $\theta$。则
$$
        1\le k\le\theta,\qquad k\ne s,\qquad
                      \alpha=(s-k)/s\in(-1,1)\setminus\{0\}.
$$
去常数保证不会在 $\theta>s$ 时误选 $k=s$。令 $d=[T^{s-k}]Q$。按 G5128 先在 $(V(w,X)/a)^{1/N}$ 代入后比较 $X^i$，$i\ge2$ 时 $w^{s-k-iz}$ 的系数乘上 $\beta^i$ 为
$$
               C_i=\mathbf1_{k=\theta}F_t/(2a)+d(-1)^i
                                                    \binom{\alpha}{i}.
$$

## G5162b　两项仍都在负次区间

在 $w=w_0,\ X=2/b$，二次项的次数上界为 $4(s-1)-8z-2\le-2$，三次项的候选次数至少为 $4(s-\theta)-12z-3=D_*=1-6j-8z$。四次及以上均更低。若 $D<D_*$，由 [G5017](../ramification-traces-20261230/filteragain80.md) 仍须 $C_2=C_3=0$。相减得 $d\alpha(\alpha-1)(\alpha+1)=0$，与 $k$ 的定义及 $F_t\ne0$ 矛盾。

故 G5128 的结论在此仍成立。若 $V^\circ-\lambda$ 为平方，选取与 $T^s$ 同首项的 $\sqrt{(V^\circ-\lambda)/a}$ 即违背此结论。
