# 不开根的系数递推

## G6743a　先从系数推出旋转特征

独立复查 G6741。写 $t=w-\beta(T)$，$z=A+C t^a$，$v=\sum_i v_i(T)t^i$，全在 $\mathbb C(T)[t]$ 内。由 $dt\wedge dT=dw\wedge dT$，比较 $v_t z_T-v_T z_t=1$ 各项，得
$$
 \begin{aligned}
   A'v_1&=1,\qquad v_2=\cdots=v_{a-1}=0,\\
    (i+a)A' v_{i+a}+i C'v_i-a C v'_i&=0\qquad(i\ge1).
 \end{aligned}
$$
第二组等式在 $a=2$ 时首行的消失区间为空。递推使一切指标模 $a$ 不是零或一的系数均为零。

## G6743b　零特征恰为一个目标剪切

令 $v^{(0)}$ 为指标被 $a$ 整除的所有项之和。它是 $\mathbb C(T)[z]$ 内的多项式。其面积项 $dv^{(0)}\wedge dz$ 只有模 $a$ 为 $a-1$ 的次数，故恒为零。于是将它写在 $z$ 的幂次中，各系数对 $T$ 的导数必为零。故 $v^{(0)}=g(z)$，$g\in\mathbb C[z]$。余下 $u=v-g(z)$ 本来就在原平面上正则，且各项只有 $t^{aj+1}$。这一步没有使用迹。
