# 不用消元的交数上界及形式核验

## G3348a　在有零因子的代数中直接降维

从 G3346a 独立重算。令 $K_0$ 为任意域，$A_*$ 为交换 $K_0$ 代数。有限非空指标集 $D$ 上有可逆元 $z_i$，它们和逆元生成代数。设 $k_i,m_i,M$ 为非零域元素，$k_i$ 两两不同，且有 $\beta\in A_*$ 使
$$
      \sum_{i\in D} z_i=-1,\qquad \sum_{i\in D} k_i z_i=0,
      \qquad (M+k_i\beta)z_i=m_i .
$$
置 $r_i=-M/k_i,\ d_i=m_i/k_i$。$r_i$ 互异。设 $U_*$ 为所有 $z_i$ 的线性张成，含一。对 $i\ne j$，
$$
           (r_i-r_j)z_i z_j=d_j z_i-d_i z_j .
$$
故所有异下标乘积在 $U_*$ 中。将第二个线性关系乘 $z_i$，得 $z_i^2\in U_*$。因 $d_i z_i^{-1}=\beta-r_i$ 且 $\beta z_j=r_j z_j+d_j$，逆元乘法也保持 $U_*$。于是 $U_*=A_*$。再用第二个线性关系去掉任一指标，得
$$
                       \dim_{K_0} A_*\le |D|-1 .              \tag{3348}
$$
无须先假定代数有限维。所有除法只涉及非零域元素或已知单位。G3346a 的 $M=m_2,\ |D|=4$ 满足这些输入。

## G3348b　形式化到哪一步

[CriticalLength.lean](CriticalLength.lean) 的 gradient_bound 同时给出有限生成模和维数界。split_impossible 再接入 G3345 的两个边界交数恒等式与 Bézout 总数假设，推出矛盾。reduced_equality 证明 G3343b 中互素条件下的整数推论。共 11 条定理的公理依赖见 [lengthlean.log](lengthlean.log)。

Lean 输入含明确的坐标生成、平面关系、梯度和交数等式。由 Newton 面推出这些输入、单支性、同一参数上的解析比较、Bézout 定理的几何使用仍是手写论证。不得把本文件标为 G3347 的完整形式证明。
