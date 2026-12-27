# 让每个远标号在同一条曲线上移动

## G2390a　沿一般标号求三阶逆解

在 $\mathscr T$ 上取参数点 $(z,y)$，用 $\xi=\nu/t$ 展开。在实际标号处要求
$$
       w=yt\,T(\xi),\qquad \mu L/w^r=Z(\xi),\qquad
                           T(0)=1,\quad Z(0)=z .
$$
对整条 $\mathscr T$ 的一般点，在模 $\xi^4$ 下用下式定义 $T,Z$，
$$
 \begin{aligned}
     \sum_{j=0}^3(\xi/y)^j T^{p-j} C_j(Z)
                           &= A(z)\sum_{j=0}^3 C_j(0)\xi^j,\\
     \sum_{j=0}^3(\xi/y)^j T^{q-j} D_j(Z)
                           &= B(z)\sum_{j=0}^3 D_j(0)\xi^j .
 \end{aligned}                                               \tag{2390}
$$
实际标号处由 $y^{-p}=A(z), y^{-q}=B(z)$ 得到。一般点处直接用右边的 $A,B$，不要求这两个关于高次幂的等式也在曲线上恒成立。每阶的导数矩阵相同，行列式为 $\Delta$，按 $Z,T$ 的顺序取列。

## G2390b　各系数的形式

写
$$
 \begin{aligned}
      yT&=y+b_*\xi+d_*\xi^2+e_*\xi^3,\\
      d_*&=d_0+\lambda a_*,\qquad
      e_*=e_0+\lambda g_*+\mu_* h_* .
 \end{aligned}
$$
此处 $d_*,a_*$ 等暂为函数，不沿用 G2386 的整数下标。右边系数函数都在 $K_0(\mathscr T)$ 中，次数一致有界。因为只求三阶，$p,q$ 只进入二项式系数，第二阶未知量进入第三阶方程时最多一次。$b_*$ 即 G2379 的第一层位移。所有分母可只用 $y,\Delta$ 的幂，实际标号处都非零。
