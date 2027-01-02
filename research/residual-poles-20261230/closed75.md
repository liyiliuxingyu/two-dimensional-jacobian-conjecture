# 在截断精度上补回两个端点

## G4611a　先不认定端点系数非零

置
$$
 \begin{gathered}
  \sigma_j=P_j\sigma-D_j,\quad\mu_j=1-h_j\sigma_j,\quad
  S=\sum_{j<i}h_jP_j,\quad a=\sum_{j<i}\mu_j,\\
  \lambda=\min(l+\sigma,t+2\sigma) .
 \end{gathered}
$$
由 [G4586](../punctured-graphs-20261230/criterion74.md) 和 [G4595](../punctured-graphs-20261230/bound74.md)，$w(H)\ge a,\ \lambda\ge2a$。记 $[R]_b$ 为权不低于 $b$ 的有理函数在这一权的部分。若权严格较大，取零，否则取 $I(R)$。该记号只在已知下界时使用，对相同下界的和可逐项相加。

对两个对数导数，先按 [G4592](../punctured-graphs-20261230/depth74.md) 展开到严格高于 $a$ 的误差。未到第 $i$ 层的单项式在权不超过 $a$ 时，指数必在
$$
                            -S\le r\le P-S .
$$
确实 [G4593](../punctured-graphs-20261230/lower74.md) 和 [G4594](../punctured-graphs-20261230/upper74.md) 只须将预算处的不等号改为非严格。普通幂级数项 $(u-v)Z/(2T_0)$ 也在此界内。

## G4611b　同余与抵消

恰为权 $a$ 的单项式满足 $r\equiv-S\bmod P$，因为
$$
                         a+S\sigma=i+\sum_{j<i}h_jD_j\in\mathbb Z .
$$
因此除末层对数导数的贡献外，只需考虑 $-S$ 与 $P-S$。即使许多较低权的系数相消，合并后若进入权 $a$，仍须满足此同余。由于低权只允许严格开区间内的指数，它们实际不可能在两端留下低权升上来的项。
