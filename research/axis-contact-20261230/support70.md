# 重回有分母的对合

## G4272a　这组假设与一次判别式分开

以下使用 [G3968](../conjugate-axis-20261230/scope67.md)、[G4000](../conjugate-axis-20261230/onepole67.md) 的中间层和单分歧短截面，取一根情形及非一次解。$Z$ 有开平面 $\mathcal U=\mathbb A^2_{x,u}$，对合为 $\iota$，写 $z=x^\iota$。由 [G4009](../conjugate-axis-20261230/exceptional67.md) 至 [G4011](../conjugate-axis-20261230/units67.md)，
$$
 \begin{aligned}
  z&=Q/P,\quad P=\prod_{i\in E}p_i^{R_i},\qquad n_i=\deg_u p_i>0,\\
  \eta&=dx\wedge du,\quad \omega=-x^m\eta,\quad
  \mathcal J=\iota^*\eta/\eta=C\prod_{i\in E}p_i^{e_i},\quad
  e_i=mR_i+l_i .
 \end{aligned}
$$
各 $p_i$ 首一、既约，零曲线互不相交，是仿射直线的开子集。$B_i$ 为对应补线，$R_i$ 为 $x$ 在 $B_i$ 的极阶，$l_i\ge0$，$m\ge1$。$Q$ 和 $P$ 的最高 $u$ 系数为非零常数，$r=\deg_u Q-\deg_u P>0$。

## G4272b　两种次数

公共部分为 $\operatorname{Spec}\mathbb C[x,u,1/P]$。在这里 $p_i^\iota$ 为常数乘各 $p_j$ 的 Laurent 单项式，指数矩阵 $M$ 满足
$$
          M^2=1,\qquad e^{\mathsf T}M=-e^{\mathsf T}.
$$
写 $\rho(g)=\deg_u(g^\iota)$ 为关于 $u$ 的有理函数次数差，故 $\rho(x)=r,\ \rho(p_i)=(M n)_i$。由 $\rho(\mathcal J)=-\deg_u\mathcal J<0$，至少一个 $\rho(p_i)<0$。本组只问 $\sum n_i=4$ 时能否有多个支撑。
