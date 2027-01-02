# 三元标号与四点辫的独立算例

## G3712a　局部有序对

[triple63.py](triple63.py) 直接构造
$$
        X=\xi^2+\frac4{a-1}\xi v^a-\frac1a v^{2a},
                        \qquad Y=\xi v .
$$
对 $2\le a\le22$ 检验行列式为 $2(\xi-v^a)^2$，从 $Y=0$ 两支取局部交长。奇数时也按同时变号的商计算。另遍历至多两个标号有额外零的所有支撑，检查有序对的上界。在 $6\le n\le16$，枚举全部有序三元集对并直接用四个固定标号的权求和，复算 G3697 的两个矩。见[记录](triple.log)。

[TripleCounts](TripleCounts.lean) 检验局部系数、矩不等式到 (3701) 的推理及 $n\ge8$ 的数值矛盾。[GroupedEnds](GroupedEnds.lean) 另检验整体不等式、三行严格正差、九片端部余量及早分离阶。见[前者](triplelean.log)与[后者](grouplean.log)的依赖记录。

## G3712b　辫的非交换乘法

[braid63.py](braid63.py) 枚举 $S_3$ 中乘积为三轮换的 $54$ 个有序四换位组，逐个执行 Hurwitz 移动。两种 G3710 的辫都无不动组；只转全组三次或只转两对各三次时全部固定，见[记录](braid.log)。

[TwistAction](TwistAction.lean) 在抽象群中证明二点与四点整转的共轭公式，以及阶三元素的模三余二次幂不能固定使它取逆的元素，见[记录](twistlean.log)。将几何的高度运动识别成这些整转仍依赖 G3710。
