# 有限奇异参数不够支付高次数

## G6129a　两个不同的二重轴

设补充行的本原像在各有限参数处的支重数为 $r_\alpha$，令 $v=\sum_\alpha(r_\alpha-1)$。由 [G369](../orbits-20261220/primitive21.md)，轴本身光滑，上面各点的局部次数为 $r_\alpha+1$。因此 [G368](../orbits-20261220/crossing21.md) 的 Euler 权为 $2+v$，所选浸入轴权为二。即使两条轴同像，两条积分也分别计入。于是
$$
                         v\le M-5=a-2 .
$$
由 [G384](../ramification-20261220/moment22.md) 的二重轴公式，$\Omega=4v$。用 [G6123](../corner-valuations-20261231/residualpair93.md) 的片对内积，仍扣去 G6128 的自比较，得到
$$
          c^2\le \frac{(M-1)(M-4)}2(1-R)+(M-1)(M-2)v .
$$
$R$ 的系数为负，来自 $\gamma(2)-1$。有限奇性修正却为正，不能因求上界而丢掉。

## G6129b　合并上、下界

若 $c>1$，由 [G6066](../corner-valuations-20261231/layerpolar93.md) 排除 $c=2$。$c\ge3$ 时每个非恒等旋转至少损失一，故 $R\ge c-1$。由 G6128 或 [G6126](../corner-valuations-20261231/cubictail93.md)，
$$
                       c\ge\lceil T/2\rceil-2>a^3/2 .
$$
另一方面
$$
               c^2\le(a+2)(a+1)(a-2)<(a+2)^3<a^6/4 .
$$
最后一步由 $(a+2)/a\le5/3$ 及 $a^3\ge27$。矛盾。这样用有限奇性权与两种交数，已经在 G6128 假设下消去多共轭的同层补充行，未用真像末层假设。
