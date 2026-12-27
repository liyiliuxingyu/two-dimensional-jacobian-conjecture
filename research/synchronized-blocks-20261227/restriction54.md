# 父层的旋转在子圈上是哪一个幂

## G2601a　不只求子群的阶

在真节点 $v$ 写
$$
             R_v=1+D_v M_v,\qquad
             R'_v=1+D_v w_v,\qquad s_v=M_v/w_v .
$$
若 $c$ 为任一直接后继，则 $B_v=\phi_v R_v,\ B_c=\phi_v R'_v$。在同一基点上取正向外圈 $\omega_v,\omega_c$。有
$$
       \left.\omega_v^{R_v}\right|_{\operatorname{supp}\omega_c}
                        =\omega_c^{s_v R'_v}.                  \tag{2601}
$$
右侧按子支撑取值。G2301 只需两者生成同一循环子群，现须辨别两个生成元的相对方向。

## G2601b　用循环方程计算方向

在 (2298) 的外部模型中，先按 $z$ 投影。绕整个目标大圆正向 $R_v$ 周，$z$ 在无穷外圈正向绕一周，$z^s-\alpha^s$ 的绕数为 $s=s_v$。故 $b$ 乘 $\exp(2\pi\mathrm i M_v/\phi_v)$。

在子支撑上绕子盘正向 $R'_v$ 周，$z$ 在一个简单的子方向附近正向绕一周，故 $b$ 乘 $\exp(2\pi\mathrm i w_v/\phi_v)$。连接路径来回的延拓与乘单位根交换。两次计算给 (2601)，也说明 $\omega_v^{R_v}$ 与围绕各整体子盘的粗层作用交换。由 G2299 的同一组路径比较，结论在实际置换上成立。
