# 小次数端点的两个独立限制

## G4223a　端点没有沿用严格下降

按 [G3921](../volume-form-20261230/exceptional66.md)，$S$ 图 $s=n=a$ 时，首式的衰减量是 $(ar-1)L$。只有在 $r>1/a$ 时才可用非零极点试验。此时 [G3922](../volume-form-20261230/threshold66.md) 的两个界都严格排除 $k>1$。到等号后，对固定非零 $x$ 只比较首一方程的有界系数，不再要求衰减量为正。所有真轴的 $f$ 极阶相对 $S$ 至多 $1/a$。

于是 [G3923](../volume-form-20261230/lasts66.md) 中 $H=-S^2 J_S$ 的第 $a-j$ 次系数关于 $S$ 至多 $\lfloor j/a\rfloor$ 次，因而 $H=H_0(f)+c_1 S$。在原平面取 $Q=1$ 得 $D\mid H_0$，此处所用的是四个生成元在 $W,Q$ 中为多项式，没有要求平面参数在 $Z$ 的每点给坐标。

## G4223b　原函数必须在平面上相减

若体积系数化为 $C Q^\epsilon$，$\epsilon=0,1$，则在 $W,Q$ 平面上两多项式原函数之差为全微分。按 [G3924](../volume-form-20261230/lastw66.md) 和 [G3925](../volume-form-20261230/residue66.md)，分别得到 $\beta=0$ 或全部根为零。后一种又由覆盖排除 $a>1$。到 [G3926](../volume-form-20261230/start66.md) 才能认出删真轴的开集为仿射平面。

本次核对没有发现上述换图中偷用平面结论的步骤。一般曲面归约仍依赖 G4220 的输入。[QuadraticFlow.lean](QuadraticFlow.lean) 与[报告](quadraticflowlean.log) 检查本组十一条代数命题，未涵盖纤维化与有限正规化。
