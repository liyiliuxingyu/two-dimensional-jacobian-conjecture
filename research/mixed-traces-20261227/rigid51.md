# 固定整数后分裂方向只有有限多种形状

## G2289a　先消去两个自由参数

在 G2288 中固定有序重数 $u_j$ 及周期倍数 $P_v$。则不同方向 $\alpha_1,\ldots,\alpha_s$ 的构型模共同仿射变换只有有限种，且把前两点定为零和一后，其余坐标都为代数数。

先平移使 $\sum_j u_j\alpha_j=0$。按 $H(z)\mapsto b^{-N_H}H(bz)$ 可进一步令第一临界值为一，仍有 $H'$ 首一。按 (2288)，只需依次取 $\eta_j\in\mu_{P_v},\ \eta_1=1$。对未知数 $\alpha_j,c$ 解
$$
 \begin{gathered}
       H(z)=c+\int_0^z\prod_j(t-\alpha_j)^{u_j}\,dt,\\
         \sum_j u_j\alpha_j=0,\qquad
               H(\alpha_j)=\eta_j\quad(1\le j\le s).
 \end{gathered}                                                \tag{2289}
$$
只保留方向互异的解。

## G2289b　排除正维解族

考虑任一解处的齐次线性化，记多项式的变分为 $\dot H$。首项不变且中心已定，故 $\deg\dot H\le N_H-2$。临界值固定给 $\dot H(\alpha_j)=0$，而 $\dot H'$ 被 $(z-\alpha_j)^{u_j-1}$ 整除，故 $\dot H$ 被整个 $H'$ 整除，只能为零。再从
$$
                  \dot H'/H'=-\sum_j u_j\dot\alpha_j/(z-\alpha_j)
$$
得各 $\dot\alpha_j$ 与 $\dot c$ 都为零。于是每个保留解孤立。代数集有有限多个不可约分量，这些点各自构成零维分量，故有限。给方向差乘积另加一个逆元变量后，零维方程组定义在分圆域上，由消元即得代数性。未断言每种构型都能延拓。
