# 同时处理多个非固有分量

## G5035a　全局假设

取复正规仿射曲面到平面的次数 $d$ 的有限映射。指定若干互不相交的轴 $D_a\simeq\mathbb A^1$，轴外为局部同构，轴上满足 G5029 局部模型，允许 $e_a=1$ 的非分歧轴。这里假设每个互异的像曲线 $\Gamma_i$ 都有有限的本原多项式参数 $\phi_i(t)$，轴 $D_a$ 到相应正规化的多项式记为 $P_a$，次数为 $f_a$。参见 [G380](../ramification-20261220/review22.md)、[G1968](../slice-differences-20261226/quotient48.md) 对平面 Keller 映射的几何背景。

令 $A_i$ 为像为 $\Gamma_i$ 的轴下标集，置
$$
   S_i=\sum_{a\in A_i} e_a f_a,\qquad
             \omega_i=\sum_{a\in A_i}(e_a-1)f_a .
$$
沿 $\phi_i$ 换底，在一般点删除全部轴片及其重数。取剩余约化曲线的正规化，分量的次数为 $l_C$，光滑射影模型的亏格和无穷点数为 $g_C,b_C$。有 $\sum l_C=d-S_i$，不存在剩余片时取空和。

## G5035b　有限参数的三种数据

记 $\gamma_i$ 为 $\Gamma_i$ 的约化方程，$t_0$ 对应一条分析支 $B$。在此处定义
$$
 \begin{aligned}
 c_i(t_0)&=2\delta_B+
     \sum_{\substack{A\ne B\\A\text{ 属于 }\Gamma_i}} I(A,B),\\
 h_a(t_0)&=\sum_{P_a(u)=t_0}(\operatorname{ord}_u(P_a-t_0)-1)
                         \qquad(a\in A_i).
 \end{aligned}
$$
异支求和只取同一点的像芽。其余像曲线的贡献由 $\operatorname{ord}_{t_0}(\gamma_j\circ\phi_i)$ 计数。
