# 拆开的中心能否相互抵消

## G5568a　先去掉窄区间的限制

在 [G5248](../branch-moments-20261231/slopes83.md) 的真实偶次模型中，取 $j\ge2$ 偶，$z\ge1$，记
$$
  s=j+z,\quad N=2s,\quad \mu=5j-2,\quad n=4s-\mu,\quad
             \rho=3s-\mu,\quad g=\gcd(s,n).
$$
由 [G5061](../ramification-traces-20261230/evensetup80.md)，$n\ge2$ 且 $n\ne s$。由于 $g$ 整除两个不同的正整数 $n,s$，
$$
                    3g\le n+s=5z+2,\qquad 5\nmid g .
$$
中心为 $\omega^g=1$。$z=1$ 时 $g=1$。$z=2$ 时 $g\le4$，又 $s,n$ 均偶，所以 $3\nmid g$。这些小值在分开三次单位根时有用。

## G5568b　与上一卷的接口

在 [G5072](../ramification-traces-20261230/fullcount80.md) 的普通部分选非空的一组完整分量，假设没有外侧支。目标是先证明在每个非单位中心只能取五条或零条，在中心一只能取三条普通支或零条。由 [G5566](../separated-heights-20261231/narrowresult86.md)，若 $j\ge z+2$，这就排除了所有不含外侧支的选择。其余区间还要复查分量论证。

按 [G5067](../ramification-traces-20261230/earlygaps80.md)、[G5068](../ramification-traces-20261230/lategaps80.md) 对中心分类。两类局部模型不同，先在低次迹中分离第二类。这里的“完整分量”是指在底参数上取整个几何分量，不预设某个中心的全部支都落在该分量上。
