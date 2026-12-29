# 高重根处的严格次数缺口

## G2901a　一个局部正整数

取 $\Delta_c^+=A_c-B>0$，以加号区别底圆盘。设 $M_c$ 为本处对域次数的贡献。由 G2875 和 G250d 得
$$
 \begin{aligned}
      K_c &= \frac{p+q}{pq}M_c
                         -\sum_{t\to c}\frac{L_t}{g_t},\\
      \frac{p+q}{pq}M_c
          &\le \frac{(p+q)\big(\Delta_c^+(B-2B_c)-B_c^2\big)}
                           {(p+q)(B-B_c)-1}
            <\Delta_c^+ .
 \end{aligned}                                                  \tag{2901}
$$
最后一项交叉相乘，差为 $\Delta_c^+((p+q)B_c-1)+(p+q)B_c^2>0$。故 $\Delta_c^+-K_c$ 是 $\beta_c$ 的正整倍数。每个局部部分的 Euler 特征严格为负，且
$$
 \beta_c N_c=\Delta_c^+-K_c+B_c+\sum_{i\in J_c}e_i h_i
                                      \ge 2\beta_c .
$$

## G2901b　哪条边界会带负号

这里 $V$ 的外圈切向量绕数为负，内圈为正。由此不能断言 $V$ 在每个局部部分上的次数等于正负绕数之和，外圈不一定覆盖同一个目标圆。事实上在缩小的目标尺度上，它们会分到多个不同中心。直接把全部外圈绕数相加当作某个目标点的原像数，会与 (2901) 冲突。后文将分别处理每个中心。
