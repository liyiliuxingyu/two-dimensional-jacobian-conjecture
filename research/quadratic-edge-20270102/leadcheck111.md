# 首边证书的形式化范围

## G7505a　从微分到四个系数

[ContactGap.lean](ContactGap.lean) 的 $\mathrm{transport}$ 与 $\mathrm{contact}$ 对一般幂指数工作。$\mathrm{orderThirteen}$ 取具体的 $2,3,12$。$\mathrm{sameSquare}$ 在常数项均为一时排除另一平方根，$\mathrm{fourGaps}$ 则从次数与整除直接得四个缺项。这几条定理不要求先清除 $g$ 的高次系数。

同一文件的 $\mathrm{cancelE}$ 与 $\mathrm{nonzeroFirst}$ 从整式条件导出消去和归一的合法性。它们没有把乘子表的 $537$ 行逐一形式化。十条定理的依赖见[记录](contactgaplean.log)。

## G7505b　从多项式到首式对

[整数程序](edge111.py) 重建 [G7493](fifth111.md) 的四个本原式并对照[乘子表](edgecert.tsv)。消元矩阵的主元顺序不参与逻辑必需的逐项核乘。代回 [G7500](solvequad111.md) 的两个首式时还可直接在 $\mathbb Q[\xi]/(\xi^2+3)$ 中重算 [G7502](checktop111.md)，这一步将与下层方程共同检验。

以上步骤没有使用从无穷根盘推导三张图的全部细节。由一般二维多项式对归约至 [G7488](minimal111.md) 的条件依赖前卷，因此即使局部系数系统完整排除，仍须保留适用范围。
