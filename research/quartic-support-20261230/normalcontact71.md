# 负极阶支撑的统一计数

## G4299a　按底极阶归一

取 [G4039](../conjugate-axis-20261230/smallroot67.md) 至 [G4040](../conjugate-axis-20261230/matching67.md) 的 $b=u+\psi(x)$，记
$$
    \alpha=\rho(b)/r,\qquad
    \delta=(r-G_0-1)/r,\qquad 0<\delta<1 .
$$
暂取任一满足 $\rho(f)<0$ 的分母因子 $f$，$n_f=\deg_b f\ge2$。其关于 $x=\infty$ 的 Puiseux 根为 $b_i$。设 $\lambda_i$ 为根的首指数，即按 $x$ 的幂记极阶。记 $c_i=\rho(b-b_i)/r$，则
$$
  \sum c_i=\rho(f)/r<0,\quad c_i\ge-\delta,\quad
  \sum\lambda_i=\deg_x f(x,0)\in\mathbb Z_{\ge0}.
$$
常数项不能恒零。前卷有一个指标使 $b_i$ 与 $b$ 的首项完全相等，称其匹配。故 $\alpha>-1$ 是非整数有理数，分母 $h$ 在二与 $n_f$ 之间。

## G4299b　重复的首项也要计入

设恰有 $t$ 个匹配根，按重数计入各首项。匹配根所在的每个轨道由根式参数的单位根作用产生，首系数的 $h$ 种旋转等频出现。因此这些轨道共有 $ht$ 个根，其中 $t(h-1)$ 个不匹配。记其余 $n_f-ht$ 个根为集合 $J$。对不匹配的根有 $c_i=\max(\alpha,\lambda_i)$，从而
$$
               t(h-1)\alpha+\sum_{i\in J}\max(\alpha,\lambda_i)
                         < t\delta <t .
$$
同一轨道可以贡献多个匹配根。以下分析不要求所有 Puiseux 首项互异。
