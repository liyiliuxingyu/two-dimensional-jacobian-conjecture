# 固定字符的幂次足以控制正则商

## G4033a　固定曲线的方程

置 $g=\gcd(c,A-1)$，$w=a^{c/g}v^{(A-1)/g}$。则
$$
              \mathcal J=-D w^g,\qquad w^\iota=C_1/w .
$$
后一式来自 $\mathcal J^\iota=1/\mathcal J$，且 $C_1$ 为非零常数。由 G4012，$F$ 整除 $1-Dw^g$。在环面上 $w$ 是本原字符，可用 Bézout 等式将它补成两个 Laurent 坐标之一。故每个 $w-\lambda$，$\lambda\ne0$，在环面上都不可约，在平面上也不可约，因为不含 $a,v$ 因子。于是 $F$ 正比于其中 $k$ 个不同因子的积，$1\le k\le g$。

## G4033b　没有漏掉的公共曲线

每个被选中的因子给一条逐点固定曲线，故其 $\lambda$ 满足 $C_1/\lambda=\lambda$。于是 $F^\iota/F$ 为常数乘 $w^{-k}$。由 $F^\iota\mathcal J=F$ 得
$$
                         k=g,\qquad A_0\in\mathbb C^\times .
$$
应用 G4013，全部补线仅有 $B_1,B_2$。G4032 已给 $B_1$ 为真轴，故由 $t:X\to\mathbb A^1$ 满，$B_2$ 是普通线。特别 $Z$ 沿 $B_2$ 光滑，$dV$ 在其每点均非零。这个推论没有假设 $Z$ 在所有真轴上预先光滑。
