# 从伴随曲线的另一除子复算

## G5046a　有限处的除子

在 [G4973](../shift-relations-20261230/gluing79.md) 的曲面上用 $L=wS^4-S^2+c$。第一图上它的零除子为 $\mathcal E$。在第二图上 $L=x/b$，故总有理除子为 $\mathcal E-L_1$，$L_1$ 为 $b=0$ 的直线。限制到伴随曲线的正规化，有限处的阶之和是
$$
               (\mathcal E\cdot\mathcal D)-(L_1\cdot\mathcal D).
$$
即使某个点同时属于两条线，也应先按各局部方程分别取阶再相减。由 G5021 及异支的交数相加，或用 [G1969](../slice-differences-20261226/companion48.md)，第一项为 $2\delta$。[G5004](../shift-relations-20261230/twoaxes79.md) 给第二项 $4N-2$。

## G5046b　无穷处的极点

以下参数 $t$ 指像曲线的正规化参数，以免与曲面第二图的 $b$ 混淆。三条近支各有 $S\sim r/t,\ w\sim-ct^4$，故 $L$ 趋于 $c(1-r^4)\ne0$，其中 $r$ 为 [G4990](../shift-relations-20261230/closequintic79.md) 的三次因子根。每个远支上 $w$ 极阶四，$S$ 极阶 $4q$，故 $L$ 极阶为 $16q+4$。由 [G5002](../shift-relations-20261230/onecomponent79.md) 的支数，得到
$$
             2\delta=4N-2+(d-5)(16q+4)=96q^2-6 .
$$
这次复算用到无穷支的类型和次数，不用 G5045 中三个共轭差的具体阶。即便分开在多个完备分量上计算后求和，主除子总次数仍为零。
