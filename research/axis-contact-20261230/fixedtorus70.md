# 固定曲线用尽一个单项式的全部因子

## G4282a　外积的正则商是常数

记 $g_*=\gcd(e_1,e_2)$，取本原字符 $v=a^{e_1/g_*}f^{e_2/g_*}$。有 $\mathcal J=C v^{g_*}$，且 $v^\iota=C'/v$。按 [G4012](../conjugate-axis-20261230/fixedfactor67.md)，写固定曲线的约化方程为 $F$，$\Omega=F\eta$，有
$$
                  F\mid 1+\mathcal J,\qquad F^\iota\mathcal J=F .
$$
在环面上 $v$ 可补成一对 Laurent 坐标。因此各因子 $v-\delta$，$\delta\ne0$，在环面上既约。它们不含 $a,f$ 因子，在原平面上也既约。于是 $F$ 只差常数等于若干这样的因子之积。

每条选中的曲线都逐点固定，故 $\delta^2=C'$。若选中 $k$ 条，则 $F^\iota/F$ 正比于 $v^{-k}$。比较指数得 $k=g_*$，所以 $(1+\mathcal J)/F$ 为非零常数。

## G4282b　没有未计入的补线

由 [G4013](../conjugate-axis-20261230/constanttrace67.md)，不可能有曲线同时漏出两张开平面。具体地，$\eta+\iota^*\eta$ 沿这样的曲线必为零，故它逐点固定。由 G3943，它只能是真轴，则两项都至少有二阶零，与 $\Omega$ 只有单零矛盾。

所以 $Z\setminus\mathcal U$ 的全部补线就是 $B_1,B_2$。$B_1$ 已是真轴。由删真轴的 $X$ 仍满射到底，$B_2$ 必是普通线，故 $l_2=0$。
