# 即使两个水平集都在也不能在五倍数曲线上分歧

## G6094a　一个置换不能同时固定那一对点

对 $x\in V$，若 $w x=x$ 又有 $w(Qx)=Qx$，则由 $Qw=wT$ 有 $Qx=wTx$，再由 $w$ 的单射性得到 $Tx=Qx$。这不可能，因为 $Tx\in V,\ Qx\in V'$。故 $w$ 不能同时固定 $x,Qx$。

设 $b\in B$ 且 $w b=b$。若 $w$ 固定 $PQ B$，由与 $P$ 交换也固定 $Qb$。对 $x=Qb\in V$ 用上段即矛盾。若 $w$ 固定 $QP B$，则取 $x=Pb\in V$，$w$ 既固定它又固定 $Qx$，也矛盾。于是 $w$ 移动 $B$ 中每一点。因 $TB=B$ 而 $w$ 的支撑与其 $T$ 像不交，只能 $B=\varnothing$。

## G6094b　范围

G6083 的表示一律有 $s_5=0$。允许两条水平集同时存在，未要求这两条的支撑也为零。由对称性，对单独的 $\Gamma_-$ 也成立。对具体的 Keller 有限正规化或中间层，若真分歧像只在这里的三条曲线上，各有限结点的条件由 [G380](../ramification-20261220/review22.md)、[G383](../ramification-20261220/cycles22.md) 如 [G5917](../triangle-families-20261231/nobranch91.md) 得到。故五倍数曲线不能是真分歧像。

[TwoTangencies.lean](TwoTangencies.lean) 的[五条定理](twotangencieslean.log)核对 G6089 的动点推断和本章末步，包括最后两个乘积次序。接入路径、局部支条件及选择曲线仍为手证。
