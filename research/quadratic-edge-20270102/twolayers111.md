# 把两个目标按 z 的次数完全拆开

## G7508a　保留最高三项的精确方程

接 [G7502](checktop111.md)，在第二张图使用 $F_zG_q-F_qG_z$。以下撇号对 $q$ 求导。由 [G7499](normalization111.md)，比较 $z^4,z^3,z^2$ 三项，依次得到
$$
 \begin{aligned}
       3 A D'-2 A'D&=-Cq,\\
       3 A U'+2 M D'-A'U-2D M'&=-Cb,\\
       3 A V'+2 M U'+N D'-2 D N'-U M'&=0.
 \end{aligned}
$$
第一个等式已在 [G7502](checktop111.md) 检查。第二个只含 $M,U$ 及已知首式，第三个在 $M,U$ 固定后只含 $N,V'$ 的线性项。$R$ 尚未出现。

## G7508b　未使用的两条方程

剩下两式为
$$
        2M V'+N U'-U N'-2D R'=C\ell,\qquad NV'-U R'=0 .
$$
$\ell$ 是原第二张图缩放后出现的常数。以下不会用这两个等式来消元。因此不必先判断 $\ell$ 能否由第一组三式确定，也不需要解 $R$。若第一组三式和相应的整性条件矛盾，那么加入低次方程仍无解。

[Lean 文件](LayerConflict.lean) 中 $\mathrm{splitJac}$ 把全部五个系数与偏导乘积直接比较，防止分层过程中漏项。
