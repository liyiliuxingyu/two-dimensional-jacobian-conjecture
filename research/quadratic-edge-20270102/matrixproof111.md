# 在 Lean 内直接验证两张数表

## G7542a　明确地给出左逆

对 [G7534](firstsolve111.md) 的十阶方阵和 [G7538](minors111.md) 的七阶方阵，[形式文件](LiftedMinors.lean) 在 $\mathbb Z/19\mathbb Z$ 内列出矩阵及各自的左逆。$\mathrm{product10}$ 和 $\mathrm{product7}$ 分别核对一百个和四十九个乘积条目等于单位阵条目。每个条目在 Lean 内核中按有限求和求值，随后用矩阵外延性合并。

由 $\det(BA)=\det B\,\det A$，左逆存在即推出 $\det A\ne0$。$\mathrm{nonzero10}$ 与 $\mathrm{nonzero7}$ 分别给出两张表的非零结论。这一验证没有使用 [G7539](integerdet111.md) 的具体整数行列式数值。

## G7542b　范围和缺口

[依赖日志](liftedminorslean.log) 给出十一条声明的实际依赖。矩阵求值使用内核判定，没有引入编译器运算正确性的额外公理。表中只固定 $\xi\mapsto4$ 的一组矩阵，这已足够按 [G7541](lift111.md) 推出非零。

从原微分方程到表中数值的逐项生成仍由 [G7529](ptorder111.md) 至 [G7537](interpolate111.md) 的数学推导及[脚本](minor111.py) 完成。尚未在 Lean 中构造整个局部化环并证明数表正是原矩阵的像，故本章不把全部系数消元称为已形式化。
