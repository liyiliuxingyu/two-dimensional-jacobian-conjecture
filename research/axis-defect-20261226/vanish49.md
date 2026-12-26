# 两个不同大小的变换

## G2101a　第一种消失

若 $\Delta_p\ne0$ 且 $S_1^+\ne0$，G2100b 的乘积非零。按 [G1934b](../slice-differences-20261226/identity48.md) 的正交性界，第一因子可先减去指标的均值，第二因子用 (2100a)。两者的归一化范数之积至多为
$$
     \frac{D}{2\sqrt p}
             \sqrt{\frac D{\varphi(D)}\frac{pP}{\varphi(pP)}}<D/2 .
$$
两个次数比均小于二且 $p\ge7$。非零代数整数被 $T$ 整除时归一化范数至少为 $T$，矛盾。因此此时 $S_1^+=S_1^-=0$。

## G2101b　第二种消失

若 $\Delta_p=0$，$d$ 的频率只在 $P$ 或 $h$ 的倍数出现。因此 $d$ 是模 $h$ 的函数和模 $P$ 的函数之和。因值域为 $-1,0,1$ 的子集且其和为零，[G1912b](../terminal-pairs-20261223/periods47.md) 的跨度论证排除两项同时非常数。

假如只依赖 $y$，则用 [G1910](../terminal-pairs-20261223/projected47.md) 的单行 $n=1,\ g=h$。只有这一行需要取模，故只用 $s\ge1$。有 $\sum_{z=0}^{h-1}v_z\alpha^{a z}\in P\mathbb Z[\alpha]$，其中 $p\nmid a$，$v_z$ 是 $x+pi=z$ 上的正组点数。每个 $1\le v_z\le P-1$。由 $\Phi_h$，固定 $x$ 时各 $v_{x+pi}$ 模 $P$ 相同，因而整数相等。这将给出 $p\mid m$。

若只依赖于模 $h$ 坐标并且 $\Delta_P\ne0$，用 G1933a 的切片 $c$ 及 (1934) 的 $n=1$，所需的 $P\nmid m$ 已知。$D_v C_{1-Pv}$ 的每个整数基坐标绝对值至多 $h^2$，因为 $\Phi_{p^2}$ 消去每个单项时对每坐标的贡献至多一。由 [G2009a](../slice-differences-20261226/denominator48.md) 每项均为零。然而取 $Pv\equiv1\bmod h$，有 $D_v\ne0$ 且 $C_0\ne0$。此处未用互异素因子的 G1933b。
