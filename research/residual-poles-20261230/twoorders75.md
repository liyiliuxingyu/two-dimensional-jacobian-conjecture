# 两个整除条件和一个公共次数

## G4632a　分母指数乘交数

在 G4628 的最大值公式中，取 $i=0,\ j=j_\alpha$ 得 $p_\alpha\ge r_\alpha j_\alpha$。反过来，达到该最大值的项全有 $j\ge\lceil p_\alpha/r_\alpha\rceil$。故 $h_\alpha$ 被 $(z-P_\alpha)^{\lceil p_\alpha/r_\alpha\rceil}$ 整除。由 G4631，
$$
                  p=r j_0,\qquad Q=s j_1,\qquad j_0,j_1\ge1 .
$$
最后用到 $p,Q>0$。这与 [G4533](../punctured-graphs-20261230/specialorder74.md) 的单点计算相容，另一分母因子在本点只贡献一个单位。

## G4632b　两个乘积在无穷的极阶

$A$ 在 $\bar C_f$ 的平面部分正则，在各有限缺点取 $0$ 或 $1$，且非常数。故它与 $A-1$ 的唯一极点都是 $P_f^*$，极阶相同，记为 $H>0$。$z$ 在该点极阶为 $Q$。于是
$$
              \deg_z h_0=t_0+j_0=H=t_1+j_1=\deg_z h_1 .
$$
具体地，在该点取参数使 $z=\tau^{-Q}$。一般纤维的 $Q$ 个 $A$ 值都以非零首项按 $z^{H/Q}$ 增长，乘积首项不消失。对 $1\le i\le Q$，$[A^i]R$ 是 $Q-i$ 个根乘积的和乘常数，故其 $z$ 次数至多 $(Q-i)H/Q<H$，零系数也允许。
