# 取消五次下界中的多支撑限制

## G4304a　四次的最后一项

在 G4288 全部假设下，若 $E$ 只有一个指标，[G4011](../conjugate-axis-20261230/units67.md) 给 $\rho(f)=-n_f<0$。若 $n_f=4$，G4300 处理正方向，G4301 与 G4302 处理负方向，除不满足有理性的情形外均得到对一个平面变量为一次的坐标形式。由 G4298 不可能。

结合 [G4044](../conjugate-axis-20261230/four67.md)、[G4287](../axis-contact-20261230/summary70.md) 与 G4289 至 G4296 的复查，得到以下条件下界
$$
  \boxed{\quad 5\le\sum_{i\in E} n_i\le N_T-r,\qquad
                   5m\le G_0\le r-2,\qquad r\ge5m+2 .\quad}
$$
中间的不等式由 $R_i\ge1$、$e_i\ge mR_i$ 直接得到，不要求约分分母无重根。

## G4304b　证明状态与下一段

这是以指定中间层及前卷几何归约为前提的手写证明候选。重点待复核处有匹配轨道计数、一般纤维的基域变换、[G4096](../punctured-chart-20261230/summary68.md) 的既有排除及 [G4039](../conjugate-axis-20261230/smallroot67.md) 的接触尺度。[QuarticContact.lean](QuarticContact.lean) 验证十五条局部命题，见[报告](quarticcontactlean.log)。其中没有形式化 Puiseux 展开、曲面的构造或分歧公式。

下界只限制有分母对合的特定分支。下一步考虑更高次数与多条支撑，寻找能代替逐次枚举的统一条件。
