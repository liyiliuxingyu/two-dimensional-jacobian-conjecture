# 第四根系数为零时剩余的线性检查

## G7623a　只含自由度的两式

若 $w_4=0$，则 [G7617](fourbyfour112.md) 的后两行正好给
$$
                \rho B_4=0,\qquad s_5 w_5+\rho B_5=0 .
$$
令 $\mathcal T$ 为这两式关于 $\rho$ 的解集。若 $B_4\ne0$，则必须 $\rho=0,w_5=0$。若 $B_4=0$ 且 $B_5\ne0$，则 $\rho=-s_5w_5/B_5$。若两者都为零，则 $w_5\ne0$ 时无解，$w_5=0$ 时 $\mathcal T=\mathbb C$。

## G7623b　给定自由度后检查几何非零

对 $\rho\in\mathcal T$ 记 $U=aP_0-3\rho B_2,\ V=c Q_0+\rho H$。要求 [G7622](zeronext112.md) 有 $d\ne0$，当且仅当
$$
                    U\ne0,\qquad V^2=4\kappa^2 P_0^2 U .
$$
若 $P_0\ne0$，取 $d=-V/(2\kappa P_0)$ 即可。若 $P_0=0$，方程给 $V=0$，在复数域中任取 $U$ 的一个平方根。此处明确使用代数闭性，不能将充要性直接带到未扩张的有限域中。
