# 两补点判据处理任意坐标次数

## G4405a　最高次体积项没有相消

在 G4404 中，
$$
       da\wedge dw=-\lambda S\,dS\wedge dT,\qquad
       Sx=\alpha+S P_0\big(\lambda S^3T-S^j g(1/S)\big).
$$
因 $m=1$，$\omega$ 在 $dS\wedge dT$ 前的系数是 $Sx$ 的非零常数倍。由 $1\le j\le3$，第二项括号内总次数四的部分只有 $\lambda S^3T$。故其体积系数的最高齐次式为
$$
                         c S^{3h+1}T^h,\qquad c\ne0 .
$$
这允许任意 $h\ge1$。对合交换 $S,T$，固定集恰为对角线，在两条互换的删线上没有固定点。

## G4405b　补点数和极阶

商面在开平面上光滑，因为对称函数环由 $S+T,ST$ 自由生成，在两条互换线上也光滑，因为作用自由。曲面为平面加两条仿射直线，紧支撑 Euler 数为三，固定集为一。故商面 Euler 数为二。按 [G3930](../volume-form-20261230/product66.md) 商面有形式 $WW'=P(V)$，于是 $P$ 恰有两个不同单根，见 [G4017](../conjugate-axis-20261230/euler67.md)。

由 [G4036](../conjugate-axis-20261230/quotient67.md)、[G4027](../conjugate-axis-20261230/equalunits67.md)，只有一个长截面和一个短截面，分别固定。一般纤维几何整，两个目标极阶为 $2p,2p/g_*$，其中 $g_*=2q-1>1$ 且 $g_*\mid p$。两者为不同正偶数。故 G4384 的条件全部满足，G4388 给出矛盾。
