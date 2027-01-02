# 十一层计算的负次范围

## G7811a　把最低可能次数显式算出

单独复核 [G7758](../resonance-20270102/directorder114.md)、[G7759](../resonance-20270102/invertformula114.md) 的 $(19,12)$。取旧层 $\alpha$ 的 $X^h s^l$，令 $r$ 次选择 $b_* z^2$，再分别选 $c,e,f$ 次 $C,-dt,Bt^2$，余下 $R_1$ 次选 $-Pt^3$。$-\ell_*$ 一次就降十九权，可略。于是
$$
 \begin{aligned}
 i&=\alpha+5r+7c+5e+3f,\\
 7R_1&=19-i+2(h-r)-2e-4f,\\
 j_t&=3R_1+e+2f-h+r .
 \end{aligned}
$$
第二式来自 $7(3h-l)=2h+19-\alpha$。当 $i\le11$ 时要展开的 $z$ 指数至少为零，以上均为有限选择。

## G7811b　没有更低的负次

消掉 $R_1$ 得
$$
         7j_t=3(19-i)-h+r+e+2f\ \ge -3i
$$
因为 $h\le57$。所以 $j_t\ge-\lfloor3i/7\rfloor$，且 $R_1=19-i-2j_t$。由此全部可能的负次均落在 [G7758](../resonance-20270102/directorder114.md) 的行号内。只靠权等式而无 $h$ 上界，不能推出这个最低次数。

[G7779](../resonance-20270102/locallift114.md) 的提升次序也与此相容。公式先给未知参数的整系数等式，求逆只涉及已验的系数矩阵。最后才在复数域求值，不要求参数本身有约化。
