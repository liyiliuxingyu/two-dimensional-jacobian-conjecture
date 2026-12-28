# 两个阶数和一个端点次数

## G2130a　$y$ 极阶须另算

由 (2119) 计算 $G$ 的首系数在低重根 $b$ 的阶数，有
$$
   \operatorname{ord}_b [y^{n_\Gamma}]G
      =\alpha_b n_\Gamma/h+(h-\alpha_b)w/h
      =\alpha_b C_* w+w .
$$
另一方面这等于
$$
            \mathbf1_{\Gamma_0=\Gamma}
                     +\sum_{i\in J_b}s_i F_i+\eta_b .          \tag{2130}
$$
先去掉竖直因子 $x-b$ 的一次贡献。对其余每个非竖直因子，在 $\mathbb A^1_x\times\mathbb P^1_y$ 中按自己的 $y$ 次数齐次化。最高系数在 $b$ 的零阶就是闭包与 $y=\infty$ 在该点的交数，故等于正规化各支的 $y$ 极阶之和。有限参数支的 $y$ 极点只能在 $J_b$。在这些轴上 $y$ 的首个负幂系数恒非零，由 G364 的图在每点成立，因此每支贡献是其轴交数乘 $s_i$。其余极点就是 $\mathcal Q_b$。原线的贡献是整个因子的一次，不能又把其无穷点算进 $\eta_b$。

## G2130b　三行等式

令
$$
   H_i=f_i\mathcal B(\Gamma_i,\Gamma)-\mathbf1_{\Gamma_i=\Gamma}/j_i .
$$
由 (2129)、(2130)、(2124a) 的端点计数得
$$
  \boxed{\begin{aligned}
       \zeta_b&=w+\sum_{\mathcal D_b}r_i H_i,\\
       \eta_b&=w+\sum_{\mathcal D_b}s_i H_i-\mathbf1_{\Gamma_0=\Gamma},\\
       \sum_{Q\in\mathcal Q_b}m_Q&=h-\alpha_b-E_b(\Gamma).
  \end{aligned}}                                               \tag{2130a}
$$
三行的左端来自同一个有限点集，因而同时为零或同时为正。若把 $1/j_i$ 省去，前两行在有商点时一般均不成立。
