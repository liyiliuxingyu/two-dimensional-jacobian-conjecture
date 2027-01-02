# 星点不能是分母的零点

## G4628a　清除一般水平的极点

考虑
$$
              L(A,z)=f\big(A,(z-P(A))/D(A)\big).
$$
在一个零点 $\alpha$ 处写 $D=(A-\alpha)^{r_\alpha}D_\alpha$，展开 $f=\sum a_{i j}(A-\alpha)^i B^j$。一般 $z$ 时 $L$ 在此的带符号极阶为
$$
                  p_\alpha=\max_{a_{i j}\ne0}(r_\alpha j-i)\ge0 .
$$
达到最大值的各项给出不同次的 $(z-P(\alpha))/D_\alpha(\alpha)$ 的幂，不能相消。非负性来自 $A-\alpha$ 不整除 $f$。令 $E(A)=\prod_\alpha(A-\alpha)^{p_\alpha}$，则 $R=EL$ 属于 $\mathbb C[A,z]$。本组的 $E(A)$ 与支撑指标集 $E$ 分开使用。

## G4628b　缺失方向没有可去的点

若 $C_g$ 星点是 $\alpha$，G4627 说明 $R(A,0)$ 在 $\alpha$ 有 $p_\alpha+m_0+m_1>0$ 阶零，且不恒零。故当一般 $z\to0$，$R(A,z)$ 有根趋向 $\alpha$。一般 $z$ 时 $R(\alpha,z)\ne0$ 对两个零点都成立，故这些根还原为平面上 $C_f$ 的点。

在 $\bar C_f$ 取聚点，其 $z$ 值必为零，故是 $O_f$ 中的点。作为曲线有理函数的 $A$ 在此取 $\alpha$，与 G4626 矛盾。于是星点为 $\infty$，两个有限缺点正是分母的两个零点。
