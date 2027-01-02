# 一般纤维坐标和目标次数的复查

## G6690a　严格长短差不靠换底后的平面

由 G6688 和 G6689，$X_I$ 满足 [G241](../rulings-20261219/ruling18.md)，其中处处无零的正合二形式取 $dU\wedge dV$。取满的仿射直线纤维化 $z=t_I$。写 $dU\wedge dV=dv\wedge dz$，其中 $v$ 是一般纤维坐标。记 $n=\deg_v U,\ P=[v^n]U,\ D=\deg P$。一般纤维是底函数域上的仿射直线，故 $U,V\in\mathbb C(z)[v]$。

$n\ge2$ 由 [G244](../rulings-20261219/axis18.md) 的零次和一次排除。非平面时 [G243](../rulings-20261219/hamilton18.md) 给 $P$ 多项式且 $D\ge n$。若 $D=n$，[G245](../rulings-20261219/moving18.md) 的方程 $R'-P'R/(nP)=1$ 无多项式解。线性候选的常数首项会抵消，次数大于一则最高项不能消掉。若本身是平面，按 [G350](../orbits-20261220/rigid21.md) 只取能矩形化的长边。两种情形皆得 $D>n$，对 $V$ 也一样。

## G6690b　从极阶读同一约分比

由 [G244](../rulings-20261219/axis18.md)、[G343](../contact-20261220/base20.md)，一般 $U$ 纤维对 $z$ 的次数为 $n$。在 $V$ 有极的端点，面积极阶为 $1+\operatorname{pole}(V)$，故 [G243](../rulings-20261219/hamilton18.md) 禁止 $z$ 有极。余下极点正来自 $W_I$ 上 $z$ 的极轴，一般 $U$ 避开所有交点及奇点，按极阶计数即可。以 $V$ 代 $U$ 同理。结合 G6688 和 [G6666](../vertical-centers-20261231/pairstandard100.md) 所引曲线次数比得
$$
                 n=pB_I,\qquad D=pA_I,\qquad A_I>B_I .
$$
第二个等式还使用两首项系数的幂成比例，未先假设中间层有平面图。
