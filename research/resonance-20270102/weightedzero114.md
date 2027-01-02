# 十一层的代数不相容性

## G7780a　先给出较少输入的命题

设 [G7748](caseform114.md) 经过 [G7755](chartparameters114.md)、[G7756](mapweight114.md) 的归一，首式约化属于 [G7754](rootnormalize114.md)，$F_{7,36}=0$。只要求前十一层中 [G7757](jacpositive114.md) 保留的雅可比行及 [G7761](smallrows114.md) 的越界行成立。则必有 $C=0$。

证明为，[G7779](locallift114.md) 给每个所选系统的唯一解。真实系数必是该解在真实 $x,y,B,b$ 的取值。故 [G7764](productentries114.md) 的全部选中行消失，$M Z_{11}=0$。因 $M$ 可逆，应用 [G7766](constantseven114.md) 即得 $C=0$。

## G7780b　加强为全零结论

再由 [G7767](quarticproof114.md) 和 [G7779](locallift114.md)，四个自由量也必全部为零。因此前十一层所有系数及 $d$ 均为正权齐次式在原点的值，也都为零。若不预设 $C$ 非零，这一结论仅限于归一后所取的十一层。

[Lean 文件](WeightEleven.lean) 中的二十四阶矩阵推理以指定列号的等式为输入，公理检查见 [定理记录](weightelevenlean.log)。余式是这些线性组合的事实由本文列序和程序构造给出。
