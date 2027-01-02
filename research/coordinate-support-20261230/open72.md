# 分清每条曲线的两类无穷点

## G4373a　工作条件

以下沿用 [G4288](../quartic-support-20261230/scope71.md)，不扩大中间层、单分歧短截面、一根及非一次解的适用范围。开平面 $\mathcal U\subset Z$ 有坐标 $x,u$。曲面正规，$x$ 给出到射影直线的态射，$x$ 有限的部分恰为 $\mathcal U$。互不相交的补线记为 $B_j$。$x$ 在其上的极阶为 $R_j>0$，且
$$
 \eta=dx\wedge du=-x^{-m}dV\wedge dU,\qquad
 e_j=\operatorname{ord}_{B_j}\eta=mR_j+l_j,\qquad l_j\ge0,\quad m\ge1 .
$$
取 $\iota B_i=C_i$ 遇开平面的指标集 $E$。在平面中各曲线方程为 $p_i(x,u)=0$，互不相交，$p_i$ 首一，$n_i=\deg_u p_i\ge1$。这里 $C_i$ 本身是仿射直线，和它在平面中的部分可以不同。

## G4373b　底的全部极点

记 $\bar C_i\simeq\mathbb P^1$，$P_i^*$ 为 $\bar C_i\setminus C_i$ 的唯一点，$O_i=C_i\setminus\mathcal U$。由 [G4292](../quartic-support-20261230/punctures71.md)，每个 $o\in O_i$ 只在一条 $B_j$ 上，且 $j\in E$。

在曲线上，$x$ 的极点恰为 $O_i\cup\{P_i^*\}$。确实 $o\in O_i$ 映到无穷，若 $x$ 在 $P_i^*$ 有限，则首一性迫使 $u$ 也有限。这给出平面内光滑曲线上一点，其局部环已为离散赋值环，不能再对应另一个完备化点。故全部极点的阶之和为 $n_i$，记各阶为 $d_o,d_i^*$。此处无需先证明某两根同轨。
