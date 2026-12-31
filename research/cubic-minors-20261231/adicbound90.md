# 无穷形式展开和严格不等式

## G5813a　几何级数的余项趋于零

沿 G5812 取 $c=\deg C$，零多项式也记为零。置 $\sigma=\max(c/(m-3),1/(3m))$。由 [G5761](../trace-interpolation-20261231/polarweight89.md)，在权为 $w_i$ 的基元上，乘 $W$ 至 $n$ 次后的坐标 $j$ 代入 $C=C(T)$，次数至多
$$
                       (w_i+mn-w_j)\sigma .
$$
确实代入不超过原权乘 $\sigma$，基上每次约化都不升权。因 $m\sigma<d$，除以 $B^n$ 后逐个坐标趋于零。在完备域 $\mathbb C((T^{-1}))$ 内应用有限几何和余式，得 [G5787](../trace-interpolation-20261231/universalpull89.md) 的级数。行的次数固定，不影响收敛。没有将非约化代数分解为点。

## G5813b　首项是否严格领先

采用 [G5788](../trace-interpolation-20261231/universalbounds89.md) 的表和 [G5789](../trace-interpolation-20261231/characterrec89.md) 的传播。$c>0$ 时对 $n\ge1$，四次模型的归一尾项比 $U_0$ 至少低 $n(d-4c)$，五次模型至少低 $n(d-5c/2)$，均严格为正。常斜率下两者尾项次数至多 $(n-1)/3-nd\le-d$。

四次模型须 $C\ne0$ 才有非零首项。$d>1$ 时与四互素，故 $d\ge3$。首项乘 $H/B$ 后次数至多 $2-d+c$，$c=0$ 时为负，$c\ge1$ 时由 $d\ge4c+1$ 仍为负。五次模型至多 $3-d$，所以只在 $d\ge4$ 时直接矛盾。与 [G5790](../trace-interpolation-20261231/shortouter89.md) 一致。
