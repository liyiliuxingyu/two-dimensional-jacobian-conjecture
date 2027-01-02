# 允许分取外侧循环

## G5258a　最小模数

若有至少两个分量，G5257 说明每个分量都取非空、非全部的外侧解。由 [G5065](../ramification-traces-20261230/outerscale80.md)，其首项为 $\zeta^i W_* T^{N/t}$，$\zeta$ 为本原 $t$ 次单位根，$W_*^t=-3a/F_t$，$F_t$ 为 $F$ 首系数。按 $4N$ 步旋转标号不改变选择。因 $\gcd(t,s)=1$，每个分量对应模 $\gcd(t,8)$ 的若干整余类。

取能表示其选择的最小正因子 $h_*\mid\gcd(t,8)$。则 $h_*=2,4,8$，并有 $j\ge6,\ t\ge4,\ j\equiv2\bmod4$。这里已用 G5252 排除 $t=2$，$j=4$ 的单独情形只有一支。记
$$
   l=t/h_*,\quad r=N/h_*,\quad d_0=\mu/4,\quad
        S_1=\sum_{i\in I_*}(\zeta^l)^i,
$$
$I_*$ 为所取余类。由 [G5131](../outer-cycles-20261230/cosets81.md)，$S_1\ne0$，否则指示多项式被 $x^{h_*/2}+1$ 整除，模数还能减半。

## G5258b　展开中保留第二个参数

令
$$
             p_*=\frac{U^\circ}{R_0\nu^3T^{3s}}
                 =1+p_1 T^{-\mu}+o(T^{-\mu}),\qquad p_1\ne0 .
$$
这次 $p_*$ 是归一的目标值。由 [G5132](../outer-cycles-20261230/independentp81.md)、[G5133](../outer-cycles-20261230/phaseprojection81.md)，先把 $p_*$ 换为独立参数 $p$，所取外侧支在 $w^k$ 上的迹为
$$
           \sum_{i\le\lfloor k/l\rfloor} T^{ri} F_i(p),
                   \qquad F_i\in\mathbb C[[p-1]] .
$$
当 $k=l$ 时，$F_1(p)=l S_1 W(p)^l$，其中 $W(1)=W_*$。
