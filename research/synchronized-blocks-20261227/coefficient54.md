# 首差的绝对系数及局部同构

## G2617a　在每个真节点比较

写 $u=\mathcal T^{D_i}(W-\psi_i)$，其中 $\psi_i$ 是早于本阶的共同截断，$b=\mathcal T^{1/H_i}\eta$。以相同的 $\mathcal T$ 及其幂作比较。极限方程为
$$
 \begin{aligned}
           b^{H_i}&=C_i(z^{s_i}-\alpha_i^{s_i})^{w_i},\\
          \frac{du}{dz}&=\frac1{H_i}C_i^{D_i}
                           (z^{s_i}-\alpha_i^{s_i})^{w_iD_i}.
 \end{aligned}                                                \tag{2617}
$$
第一式是 G2616。第二式用 (2166) 及 $Z^\circ$ 的常数，因 $d_i=\delta H_iD_i$。这也是 G2586 在自然商上的模型，$b$ 对原来的 $\delta$ 个极限标号取同一个值。

## G2617b　用目标高度定出相位的幂

用带波浪号的量指第二块，置
$$
               A_i=\widetilde\alpha_i/\alpha_i,\qquad
                      U_i=\widetilde C_i/C_i .
$$
由积分多项式的对称性，临界值重心就是 $u(0)$。选定临界值减去重心，等于
$$
       H_i^{-1} C_i^{D_i}\alpha_i^{R_i}
              \int_0^1(x^{s_i}-1)^{w_iD_i}\,dx .
$$
积分非零，且同一目标方向在两块相同。于是
$$
             A_i^{R_i} U_i^{D_i}=1,\qquad
             U_{i+1}=U_i A_i^{M_i-w_i}.                        \tag{2617a}
$$
第二式来自 (2616)。未将临界值重心预先设为零。
