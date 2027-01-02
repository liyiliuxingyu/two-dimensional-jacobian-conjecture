# 宽区间用二次与三次项排除平方根

## G5593a　另一项投影比较

令 $z\ge j,\ \theta=\mu/2$，则 $0<\theta<2s$，且 $\theta\ne s$，因为 [G5061](../ramification-traces-20261230/evensetup80.md) 排除了 $2s=\mu$。若 $Q(T)$ 为整数 Laurent 级数，首项为 $T^s$，则它不可能与某个 $b$ 的多项式相差次数严格低于
$$
                           D_*=1-6j-8z .
$$
重新检查 [G5162](../outer-cycles-20261230/negativealpha81.md)。去掉常数。令 $k$ 为首个低项的下降量与 $\theta$ 的较小者，若无低项取 $\theta$。令 $d=[T^{s-k}]Q,\ \alpha=(s-k)/s$。则 $-1<\alpha<1,\ \alpha\ne0$。

## G5593b　为何任意中心数都适用

由 [G5083](../ramification-traces-20261230/sqrtdefect80.md)，在 $V(w,X)$ 的开根中，$X^i$ 的系数在 $w^{s-k-iz}$ 处乘 $\beta^i$ 后为
$$
                   C_i=\mathbf1_{k=\theta}F_t/(2a)
                                      +d(-1)^i\binom\alpha i,\qquad i\ge2 .
$$
在 $X=2/b$ 处，二、三次候选次数均负，至少为 $D_*$。高于三次的项低于这两项。首个线性项不影响第二、第三部分，故 $C_2=C_3=0$。相减得 $d\alpha(\alpha-1)(\alpha+1)=0$，迫使 $d=0$，违反 $k$ 的定义或 $F_t\ne0$。这里未用中心或分量数。
