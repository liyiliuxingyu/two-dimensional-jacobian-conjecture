# 精确到哪一项才能排除平方根

## G5128a　给出后面反复使用的精度

设 $Q$ 为 $T$ 的整数 Laurent 级数，首项为 $T^s$。在 G5124 的范围内，若 $P$ 为 $b$ 的多项式，则不可能有
$$
       P=Q(T)+O(b^D),\qquad D< D_*:=1-6j-8z.
$$
复核 [G5083](../ramification-traces-20261230/sqrtdefect80.md) 的式子。$0<\theta<s$。以 $X$ 为变量，令 $T_X=(V/a)^{1/N}$，由 $V=AB^2(1-X/B)^2+F$，开平方后的首项是 $X$ 的一次式。二次以上的第一批系数来自
$$
         \frac{F}{2a\sqrt{AB^2/a}}(1-X/B)^{-1}.
$$
令 $k$ 为 $Q$ 中首个非零低项的下降量与 $\theta$ 的较小者，$d$ 为下降 $k$ 的系数，可为零。置 $\alpha=(s-k)/s\in(0,1)$。

## G5128b　二次与三次同时比较

对 $i\ge2$，$X^i$ 的系数在 $w$ 的次数至多 $s-k-iz$，相应系数乘 $\beta^i$ 后为
$$
            C_i=\mathbf1_{k=\theta}F_t/(2a)
                               +d(-1)^i\binom{\alpha}{i}.
$$
代入 $w=w_0,\ X=2/b$，$i=2,3$ 的候选次数均负，且不低于 $4(s-\theta)-12z-3=D_*$。所有 $i\ge4$ 的项次数更低。按 [G5017](../ramification-traces-20261230/filteragain80.md) 分解，二、三两部分不可能以负次项开头，故 $C_2=C_3=0$。相减得 $d\alpha(\alpha-1)(\alpha+1)=0$，与 $F_t\ne0$ 及 $k$ 的定义矛盾。
