# 特征零矛盾的形式证明

## G7519a　不依赖有序域

若 $\xi^2=-3$，任意 $a,b$ 都有 $(a+b\xi)(a-b\xi)=a^2+3b^2$。取 [G7518](pairnumbers111.md) 末式的一次系数与常数项，右侧为
$$
                  863157957189198020192393832960000 .
$$
特征零域中该整数非零，与 [G7518](pairnumbers111.md) 的一次关系乘以相反符号的共轭式所得零值矛盾。此处无需给复数域指定序，也无需比较两个代数数的浮点大小。

## G7519b　形式声明的实际输入

[LayerConflict](LayerConflict.lean) 的 $\mathrm{impossible}$ 在任意特征零域内，直接以 [G7518](pairnumbers111.md) 的三式为前提证明假。$\mathrm{conjugateNorm}$ 检查所用的乘积，$\mathrm{oneNonzero}$ 同法核验 [G7501](firstroot111.md) 中 $f_8$ 的非消失。依赖见[记录](layerconflictlean.log)。

该形式证明从两条明确的数值约束开始。约束来自 [G7509](leadingmatrix111.md) 至 [G7517](consistency111.md) 的精确矩阵消去。没有把矩阵计算结果声明为一条无前提的公理，整段几何归约也没有据此完成形式化。
