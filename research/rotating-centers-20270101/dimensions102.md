# 对新下界的三次独立核查

## G6845a　量词与常数的方向

第一，G6808 的 $W$ 只在 $\beta$ 分离各图的尺度使用。其根重数下界为 $\mu\ge W/t$，另一侧的 $W\ge Ct$ 来自原多项式在线上的非零系数。二者方向相反，只有 $\mu=C$ 才能立即得到 $W=Ct$。

第二，G6833 的 $U$ 极阶 $n$ 始终正。允许有符号的是 $\delta$。若错把导数中的 $\lambda^{-\delta}$ 换成 $\lambda^\delta$，会错误地交换允许共振的一侧。G6834 只在 $\delta\ne0$ 且检查完全部可能极点后使用多项式根数。

第三，G6836 的 $w$ 同时用于两端。$w=0$ 处零权使 $P$ 为多项式，$w=\infty$ 处根分拆使自由基系数为多项式。两个正则性结论的对象不同，缺少任一端都不能从中心行取得矛盾。

## G6845b　局部形式化的范围

[OrbitBounds.lean](OrbitBounds.lean) 处理逐端消元、轨道大小、最低候选的整数限制、不同首单项式的编码和权预算。[RotationInterval.lean](RotationInterval.lean) 处理同余、整除、共振排除所用的算术、清分母后的权以及外边计算。两者不把 Puiseux 分解、正规化或有限自由基插值作为已在 Lean 中完整证明的命题。

全卷早先的 [WeightSwitch.lean](WeightSwitch.lean) 和 [BranchContact.lean](BranchContact.lean) 分别核对变比部分与交数部分的局部推论。各文件的定理逐条打印公理依赖。
