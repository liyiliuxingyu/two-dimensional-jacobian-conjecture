# 取哪一组曲线分离

## G5488a　固定原层和中间层

从 [G247](../rulings-20261219/rectangle18.md) 的复矩形假想反例出发。源坐标为 $X,Y$，目标为 $U,V$，矩形顶点为 $(pA,pB),(qA,qB)$，$p>q>1$ 互素，$A>B$。取 [G5388](../translated-contacts-20261231/fromblocks84.md) 的有限正规化
$$
           \mathbb A^2_{X,Y}\subset S\longrightarrow W
                         \longrightarrow \mathbb A^2_{U,V}.
$$
把 $W$ 到目标的真分歧像全体记为 $\mathcal T$。它们都在原映射的非固有值集内，因为任何提升在仿射源上都无分歧。也可取 $W=S$。以下在目标上标记的集合 $\mathcal A$ 包含 $\mathcal T$，且只加原非固有值分量。

## G5488b　只把不同曲线各记一次

对 $\Gamma\in\mathcal A$ 用 [G5478](../extra-meridians-20261231/cutoff85.md)、[G5479](../extra-meridians-20261231/staircase85.md) 的记号。其本原参数次数为 $pd,qd$，令 $U=T^p$。$\Omega=UV$ 的正幂部分为公共和 $D$ 的前 $j$ 项及其旋转，指数为 $\alpha_1>\cdots>\alpha_j$，分母公倍数为 $b_j$。无常数项。每层有 $b_j\mid d$，若非末层则 $d\alpha_{j+1}<1$。

$\mathcal A$ 计曲线，不计同像的轴数。特别 $W=S$ 时，可单独考察全部非固有值分量，也可以只取真分歧像。后两种选择给出的最低分离高度可能不同。
