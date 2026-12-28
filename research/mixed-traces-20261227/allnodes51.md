# 在一般局部图的每个分裂处取系数

## G2281a　从两图转回三类局部图

以下不假定 G317。采用 [G2141](../boundary-orders-20261226/component50.md)、[G2151](../boundary-orders-20261226/denominator50.md) 及 [G2165](../boundary-orders-20261226/nested50.md) 的符号。在三类局部图中取 $X=Y^q$，清除全部末线截断分母。轴 $r$ 上的 $U$ 次数为 $D_r$，置 $g=\gcd_r D_r,\ m_r=D_r/g$。固定 $U=S$ 的一块，$\mathcal T=S^{1/g}$，高度 $W=S(V-\Psi(S))$。固定任一真分裂点 $v$，置
$$
 \begin{gathered}
      d=d(v),\quad \phi=\Phi(v),\quad D=d/\phi,\quad
          \mathcal T=\xi^{-\phi},\\
      Z=P(Y)+Y^d z,\quad
      L=\prod_j(z-\alpha_j)^{M_j},\quad
         M_j=\sum_{r\text{ 在方向 }j}m_r,\quad M=\sum M_j .
 \end{gathered}
$$
$d,\phi$ 已是正整数，$\alpha_j$ 两两不同。由 (2165)，在避开子方向的紧集，$Y=\xi b+O(\xi^2)$，其中 $b^\phi=C_0 L(z)$，$C_0\ne0$。

## G2281b　不预设单值测试

由 [G2166](../boundary-orders-20261226/proportions50.md)，$W$ 在 $\xi^d$ 之前的截断取成一个长度 $\nu$ 的轨道，$\nu\mid\phi$ 且 $\nu\mid m_r$ 对每条下方末线都成立。每条这样的末线在本块的 $m_r$ 个点上，各截断恰出现 $m_r/\nu$ 次。以下固定轨道中的一个截断 $\psi$。我们要同时恢复所有方向在恰好 $\xi^d$ 处的系数，而非只判断它们与某个给定测试值的差阶。
