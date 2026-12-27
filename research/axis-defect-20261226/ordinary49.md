# 只在原平面计算普通支的余量

## G2032a　普通块的平面正规化

先取单支目标曲线 $f=0$，其正规化参数为 $t$，正规化余长为 $\delta$。取非空块 $U$，假设该块一般点上 $J=\det d(F,G)$ 可逆。于是 $U$ 约化，含 $b$ 条平面支。写各支的正规化参数为 $s_a$，到 $t$ 的局部次数 $k_a$，$d=\sum_a k_a$。$A_U\subset R_U$ 是有限双有理扩张，它们有同一个正规化
$$
   \widetilde A_U=\prod_a\mathbb C[[s_a]],\qquad
   \delta_U=\ell(\widetilde A_U/A_U),\qquad
   \delta'_U=\ell(\widetilde A_U/R_U)=\delta_U-\rho_U .
$$
假设只用于选块，补块 $V$ 允许包含任意厚分量。

对上卷 [G1964](../slice-differences-20261226/conductor48.md) 的图取此块。由 G2025 得
$$
 \begin{aligned}
     \sum_a \nu_a(J)
       &=d-b+2\delta'_U+\tau\\
       &=d-b+2\delta_U-2d\delta+I(U,V).                       \tag{2032}
 \end{aligned}
$$
这里 $\nu_a=\operatorname{ord}_{s_a}$。故不必先求图的局部余长，也能计算分歧余量。

## G2032b　换成 Milnor 数

对约化平面曲线记 $\mu_U^{\rm Mil}=2\delta_U-b+1$。采用这一公式可由沿一般投影的判别式验证，见下一节。由 (2032) 有
$$
        \mu_U^{\rm Mil}-1=(2\delta-1)d+
                              \sum_a\nu_a(J)-I(U,V).
$$
这与有限映射的片数 $\mu$ 是不同的数据。若原图上有多条普通支，只取其中一部分时，$V$ 要包括其余普通支，它们与 $U$ 相交的每个单位都要扣除。
