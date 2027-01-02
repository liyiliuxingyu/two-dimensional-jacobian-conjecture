# 外侧循环不能分开

## G5146a　归并四种选择

沿 G5124 的假设，取任一不可约分量。G5130 说明它选到非空的外侧集合。G5131 的最小余类模数只能为 $1,2,4,8$。G5135 排除二，G5136 排除四，G5141 和 G5145 在互补范围内排除八。故这个分量含全部外侧解。其他分量将无外侧解，与 G5130 矛盾。得到
$$
   \boxed{\ z\ge2j-1,\quad\gcd(j+z,5j-2)=1
                    \ \Longrightarrow\ \mathcal D\ \text{不可约}.\ }
$$
此处 $j,z$ 来自 [G4956](../shift-relations-20261230/quadraticagain79.md) 的实际偶次模型。第一张图上的代数恒等式、交环条件和 $c\ne0$ 均保留。

## G5146b　回到原平面

设 $\gamma$ 为临界像的约化不可约方程。由 [G4974](../shift-relations-20261230/openplane79.md) 与 [G4980](../shift-relations-20261230/onecurve79.md)，删去 $\mathcal E$ 后得到原仿射平面。$\pi^*\Gamma=2\mathcal E+\mathcal D$，$\mathcal D$ 一般点重数为一。故将 $\gamma$ 与原平面两坐标复合所得多项式不可约。这里没有断言该伴随覆盖自身的单值群一定为全对称群。

这一手写证明将 [G5085](../ramification-traces-20261230/outerforced80.md) 的分量数上界进一步压到一。它没有排除条件模型本身，也未处理较小 $z$ 或多个五重中心，更没有把全部潜在 Keller 反例归入这一模型。
