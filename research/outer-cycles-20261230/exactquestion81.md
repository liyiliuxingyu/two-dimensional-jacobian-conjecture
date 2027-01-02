# 从符号回到整个判别式阶

## G5088a　先固定一个源点

取 [G5029](../ramification-traces-20261230/cyclicinput80.md) 的有限复解析映射芽。上方坐标为 $(z,v)$，循环群阶为 $j$，作用为 $(\zeta z,\zeta^{-e}v)$，$(j,e)=1$。目标坐标 $X,Y$ 不变，行列式为 $z^{e-1}J_0$，$J_0$ 为单位。设 $e\ge2$。下方轴到像芽 $A$ 的本原参数盘局部次数为 $k$。置 $p=jk$。沿轴写
$$
       X(0,v)=v^{pm},\qquad Y(0,v)=y(v^p),
       \qquad \phi(t)=(t^m,y(t)),
$$
$m$ 是 $A$ 的重数，$\delta_A$ 是其正规化余长。按 $\phi$ 换底，保留一般点离轴的全部片。下方普通部分的像环记作 $R$，其正规化余长为 $\delta_R$，到 $t$ 盘的总分歧记为 $R_*$。空块的各数取零。

## G5088b　待证明的等式

[G5033](../ramification-traces-20261230/selfsign80.md) 给 $R_*\equiv k-1\bmod 2$。本卷将在同一假设下导出
$$
       R_*+2\delta_R
          =2k(e-1)\delta_A+k-1-2\lambda_{e-1}.
$$
其中 $\lambda_{e-1}$ 由第一坐标在厚轴上的一个有限维商空间计算。下标按模 $j$ 理解。在 $j=1$ 时，这与 [G2036](../axis-defect-20261226/parameter49.md) 和 [G1964](../slice-differences-20261226/conductor48.md) 一致。重点在于任意商阶下取哪个特征空间，以及为什么可以消去其余空间。
