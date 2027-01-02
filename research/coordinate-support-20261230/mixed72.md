# 支撑增多以后不能略去的矩阵检查

## G4383a　负一特征空间一维时

若 $\operatorname{rank}(1-M)=1$，则 $1-M$ 每一行都是 $e^{\mathsf T}$ 的倍数，因为 $e^{\mathsf T}(1-M)=2e^{\mathsf T}$。故可写
$$
                    M_{ij}=\delta_{ij}-u_i e_j .
$$
若 $u_i\le0$，该行非负。若 $u_i>0$，则 $u_i e_i$ 是正整数，整行非正。因此 G4380 的符号结论在这个秩条件下适用于任意条支撑。这里 $u_i$ 仅为有理数，不需要对 $e$ 作本原化。

## G4383b　一个只反驳矩阵推断的例子

取
$$
     M=\begin{pmatrix}0&-1&1\\-1&0&-1\\0&0&-1\end{pmatrix},
       \qquad e=(1,1,1)^{\mathsf T},\qquad n=(3,5,2)^{\mathsf T}.
$$
则 $M^2=1,\ e^{\mathsf T} M=-e^{\mathsf T}$，并且 $Mn=(-3,-5,-2)^{\mathsf T}$。第一行仍含正项。这说明只用两个矩阵等式和负极阶不足以应用普通微分的结论。没有声称这些数可以由曲面实现。

[weighted72.py](weighted72.py) 检查取整式、矩阵和穿孔直线微分，见[记录](weighted.log)。[WeightedResidue.lean](WeightedResidue.lean) 的十一条局部定理包括加权抵消、两个轨道界、前两项排序和两行符号，见[报告](weightedresiduelean.log)。正规性与曲线完备化仍是手写输入。
