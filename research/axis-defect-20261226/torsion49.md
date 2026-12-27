# 正规化后张量积的挠部分

## G2026a　一个不用对偶的长度解释

由 $V R_U\subset J'_U$ 以及格长的行列式公式，有
$$
  \ell(R_U/V R_U)=\ell(A_U/V A_U)=I,\qquad
                   I-\tau=\ell(J'_U/V R_U)\ge0 .             \tag{2026}
$$
两个行列式都是同一个 $K$ 向量空间 $L_U$ 上乘 $V$ 的行列式。这个作用可逆，因为 $U,V$ 在一般纤维没有公共部分。

对任意一块置 $N_U=C\otimes_B A_U$。这里的挠子模指被 $x$ 的某个正幂消去的元素，等价于在各 $C_i$ 上分别取挠子模。由 $N_V=A'/V A'$，投影给出正合列
$$
           0\longrightarrow J'_U/V R_U
                   \longrightarrow N_V\longrightarrow R_V
                   \longrightarrow0 .
$$
首项是全体挠元，因为它有限长而末项无挠。交换两块，得到
$$
           \ell(\operatorname{tors} N_U)
           =\ell(\operatorname{tors} N_V)=I-\tau .            \tag{2026a}
$$
目标有多支时，此等长只指对所有支求和。

## G2026b　多支反例

取恒等映射，目标为两条不同直线的并，$U,V$ 为各自的线性方程。正规化后两直线在不同因子上，故 $I=1,\ \tau=0$，交长损失为奇数。$N_U$ 在自身支上为自由秩一，在另一支上为长一的挠模，$N_V$ 则相反。这同时反驳了将 (2026a) 逐目标支等同的做法。

若目标光滑，则 $C=B$，两块无挠，故 $\tau=I$。这个结论允许源上的两块都非约化。
