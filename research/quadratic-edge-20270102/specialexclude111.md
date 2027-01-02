# 返回原来的短边九几何情形

## G7526a　条件性的最小参数排除

沿 [G7408](../mixed-primitives-20270102/mixedinput110.md)，假设普通矩形至少有两个不同纵首根，全部高重根在模数三时局部取等，$B=9$，并且 $u=3,v=2$。由 [G7437](../mixed-primitives-20270102/mixedresult110.md) 只余一高一低，原矩形指数 $A=27$。此处 $B$ 恢复为短边，不是 [G7525](firstblock111.md) 的换元系数。

[G7448](../mixed-primitives-20270102/singlechart110.md) 至 [G7458](../mixed-primitives-20270102/qtop110.md) 给第二张图及首式次数。[G7468](../mixed-primitives-20270102/approachq110.md) 至 [G7475](../mixed-primitives-20270102/thirdedge110.md) 提供第三张图及整性。[G7487](../mixed-primitives-20270102/conjectureexit110.md) 的 $c=1$ 归一化和 [G7523](basecheck111.md) 的两个常数项均保留非零行列式因子。故满足 [G7525](firstblock111.md) 的全部条件，矛盾。

## G7526b　其余参数没有被包含

在上述局部取等和多根假设下，若短边九仍能出现，则至少要求
$$
              u=3+8a_0,\qquad v=2+5a_0,\qquad a_0\ge1 .
$$
首个待查参数为 $(11,7)$。此时第二张图的横次也变为 $(11,7)$。直接把三次和二次的系数矩阵照搬到该图会遗漏高次项。第三张图的 $t$ 次数仍为八和五，但权与首式方程都要改变。

无穷末组、矩形分类和模数三取等的几何输入尚需独立复核。没有从该条件结论推出所有短边九候选均不存在。
