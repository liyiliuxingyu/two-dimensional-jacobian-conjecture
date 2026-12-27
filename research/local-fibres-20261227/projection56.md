# 用底投影独立计数

## G2900a　内圈上底坐标的绕数

在重数图 $t$ 暂省下标。回到 G2881 的首值式。令 $D$ 为 $\Omega$ 减去所属中心。固定 $u$，内圈顺目标正向绕行 $\ell/h^\partial$ 周。沿此闭曲线
$$
     \operatorname{wind}_0(s^g)=m/h^\partial,\qquad
     \operatorname{wind}_c x=-\frac{A'}g\,\frac m{h^\partial}.
                                                               \tag{2900}
$$
对于实际解，第一个式子由 $s^g$ 与首值的比一致趋于一得出。还需核对切向量。将 $D$ 除以固定半径，在归一化单位圆的有限小弧上选首根，用 G2881 的单根隐函数定理。近似在稍宽复邻域一致，故导数也一致收敛。于是
$$
               \frac{D}{x-c}\frac{dx}{dD}
                        =-\frac{A'm}{g\ell}+o(1).
$$
故边界上 $dx$ 无零，$dx(\tau)$ 绕数与 $x-c$ 相同。外圈上 $dx(\tau)$ 绕数合计为 $B/\beta_c$，内圈上按图合计为负数或空和。

## G2900b　真正位于原平面的临界点

记 $N_c$ 为 $S_c$ 中**一个**连通部分在原平面上的 $dx$ 零点数，按阶计重。有限轴点须另加 $(r_i-1)h_i/\beta_c$。G2898 应用到 $x$，并用 G2897a，得到
$$
 \begin{aligned}
    \beta_c\chi(S)
     &= B-\sum_{t\to c}\frac{A'_t}{g_t}m_t
                      -\sum_{i\in J_c}(r_i-1)h_i-\beta_c N_c\\
     &= B_c+\sum_{i\in J_c}h_i-\beta_c N_c,\\
    \beta_c N_c&=A_c-B+B_c+\sum_{i\in J_c} e_i h_i-K_c .
 \end{aligned}                                                  \tag{2900a}
$$
这些零点都是纤维上 $U_y=0$ 的点，因为 $dx=-U_y\,dV$。此式也说明各局部部分的此数一致，不另要求参数运输逐点保持所有临界点。
