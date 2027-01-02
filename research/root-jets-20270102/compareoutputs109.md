# 本段结果的独立检验范围

## G7387a　原函数恒等与边界样本

[脚本](adjacent109.py) 以两种展开复核反演倍数，符号计算带权导数的移位和 Wronskian 的导数。另计算若干低次原像，并核验 [G7379](nonstrict109.md) 的两个有界例子。见[原始记录](adjacent.log)。[Lean 文件](AdjacentSections.lean) 列有十六条定理，覆盖 [G7386](formalspan109.md) 所述的多项式部分。

$R>2D+2$ 的结论来自 [G7368](adjacentvalues109.md) 至 [G7377](totalderivative109.md) 的任意参数论证。脚本选取的次数范围没有承担这个推论。[G7384](highershift109.md) 和 [G7385](denominatorcheck109.md) 是可独立使用的条件推论，没有把高次目标的极阶假设从其他资料中自动推出。

## G7387b　等号情形的方向

现在检验 [G7378](onlyboundary109.md) 剩余的 $R=6,k=3$。把 $h$ 平移成无五次项的首一六次多项式。由 [G7381](neutralvalue109.md) 的最高项原像得到四条间隙和第五个非零系数。再由 [G7380](zerolow109.md) 要求 $[HP^3]$ 的三、四、五次系数消失。若能推出 $h$ 只有某种仿射对称的形状，便可重新接到 [G7340](impossibleaction109.md)。
