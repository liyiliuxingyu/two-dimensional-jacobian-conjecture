# 角差的代数和最后的复数矛盾

## G4918a　只需两个余项

记 $x=\delta_1,\ y=\delta_2,\ z=\delta_3,\ s=\phi'(y)$。由 $0<\phi''<1$ 和两端严格不同于 $y$，有
$$
 \begin{aligned}
        &0<\phi(x)-\phi(y)-s(x-y)<(x-y)^2/2,\\
        &0<\phi(z)-\phi(y)-s(z-y)<(z-y)^2/2 .
 \end{aligned}
$$
以 $a,c$ 加权并用 $ax+cz=(a+c)y$ 便得 G4912a 下界。上界另需 $x,z\in[0,1]$ 和 $(a+c)y\le2$。这个证明不需要对支撑点数目另作估计。

## G4918b　虚部严格正

[ShiftAngle.lean](ShiftAngle.lean) 检查加权恒等式、平方距离的上界、两个余项给出的角差、复指数的虚部和与实数比的冲突，见[日志](shiftanglelean.log)。后两条直接用 $0<2\Delta<2<\pi$，故
$$
                  \Im e^{2i\Delta}=\sin(2\Delta)>0 .
$$
这也说明相消条件在两个根处无法同时成立，即使允许实数比为负。

Taylor 余项如何由全段导数界推出、复系数相位如何在两根处约去，以及 G4910 的根隔离仍需正文与程序。
