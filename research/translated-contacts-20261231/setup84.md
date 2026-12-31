# 任意有限第一投影下的同像参数

## G5328a　从一般代数曲线开始

取复平面内 $r$ 条互异的约化不可约曲线 $\Gamma_i$，它们到第一坐标 $x$ 的投影有限且非常值。取光滑完备正规化 $C_i$，记亏格为 $g_i$。仿射部分的坐标函数写成 $f_i,g_i^{\rm ht}$，为避免与亏格混用，以下把第二个函数写成 $y_i$。$f_i$ 的次数为 $n_i$，有 $h_i$ 个不同极点。因投影有限，参数曲线上的仿射开集恰为这些极点的补集。允许曲线之间有非零竖直平移关系。

在每个有限参数点 $u$ 记其像为 $p_u$，记
$$
  a_u=\operatorname{ord}_u(f_i-f_i(u)),\quad
  m_u=\min(a_u,\operatorname{ord}_u(y_i-y_i(u))),\quad
  A_u=a_u-m_u .
$$
恒等为零的差取无穷阶。$m_u$ 为该分析支的重数。记 $\delta_u$ 为该单支的正规化余长，不计同点的其他支。

## G5328b　三个有限和

令
$$
 \begin{aligned}
 R_i&=\sum_{u\ {\rm fin}}(a_u-1)=n_i+2g_i-2+h_i,\\
 K_i&=\sum_{u\ {\rm fin}}(m_u-1),\qquad P_i=\sum_u A_u=R_i-K_i,\\
 M_p&=\sum_{p_u=p}m_u,\qquad A(x)=\sum_{f_i(u)=x} A_u .
 \end{aligned}
$$
最后一行遍历所有曲线。第一行用曲线分歧公式，扣去无穷贡献 $n_i-h_i$。把第一坐标的总次数记作 $N=\sum_i n_i$，另记 $P=\sum_i P_i$。单条多项式参数时 $g_i=0,h_i=1$，与 [G5108](../outer-cycles-20261230/tangentsetup81.md) 相同。目标是从两次分歧计数独立检验 [G5115](../outer-cycles-20261230/unionheight81.md)，再解除单个无穷点和无平移关系的限制。
