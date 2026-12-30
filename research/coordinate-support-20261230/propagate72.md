# 把无限的符号传递写成形式证明

## G4372a　不展开二项式也能传递

对 $p\in\mathbb Z[X]$ 设次数至多 $D$，取 $f(y)=p(y)$。记 $\delta_k(y)=\Delta^k f(y)$。假设
$$
      \delta_0(x)>0,\qquad \delta_k(x)\ge0\quad(0\le k\le D).
$$
由次数定理，$\delta_{D+1}$ 恒为零。对每个 $k\le D$ 有
$$
       \delta_k(y+1)=\delta_k(y)+\delta_{k+1}(y).
$$
故从 $y=x$ 起向右作整数归纳，上述非负性逐行保持，且 $\delta_0$ 不减，处处严格正。这个证明不需要指定最后一个非零差分的序号。

## G4372b　输入与输出

[DiagonalSigns.lean](DiagonalSigns.lean) 的 `reverseCell` 对应 G4371 中更新一格的坐标，`cutoff` 由 Mathlib 的多项式差分次数定理得到截断。`propagate`、`positive` 和 `allIntegers` 将任意次数界、有限初始非负性、初始正值和较小整数的非零性合并，推出所求整数半轴上的非零性。九条定理均有[公理报告](diagonalsignslean.log)。

代入本例应取 $b=2,x=128,D=5999$，这里 $b$ 表示整数下端。Lean 尚未生成 $\Phi$ 的系数、执行大整数行列式或验证矩阵生成程序。只有把 $\Phi$ 的次数证明及 G4371 的各项实测作为输入，才能应用这条形式化的传递定理。
