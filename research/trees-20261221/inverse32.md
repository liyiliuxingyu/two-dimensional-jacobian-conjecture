# 两张接触表的逆矩阵

## G706a　利用外部区域的对数模

仍取一个不同截断 $\alpha$，记其中心为 $P_\alpha$，属分量 $j$。在 G704 所给的多圆盘外部区域对两个调和函数
$$
               u=\log|\Phi_i|,\qquad
                    v=\log|W-P_\alpha|
$$
应用 Green 第二恒等式。按平面各圆的逆时针方向，得到
$$
   2\pi u(\infty)=
        \sum_{\beta\ {\rm distinct}}\int_{\partial\beta}
            \left(u\,d\arg(W-P_\alpha)-v\,d\arg\Phi_i\right).
                                                               \tag{706}
$$
这里先在外面添一个大圆，它给左侧，因为 $\Phi_i$ 在无穷全纯且非零。被挖去的圆在区域边界上方向相反，移至右侧后各取逆时针。角微分是对数模的共轭微分，不要求角本身单值。

沿圆周 $\beta$，$v=c_{\alpha\beta}\log|f|+O(1)$，其角微分的全变差有界，绕数只有 $\beta=\alpha$ 时为一。由 (704) 和 (705)，除以 $2\pi\log|f|$ 并令 $f\to0$ 得
$$
      k_i=\mathbf1_{i=j}h/R_i
           -\sum_{\beta\ {\rm distinct}}
                      c_{\alpha\beta}m_{i(\beta)}' L_{i(\beta),i}.
$$
同一截断的 $m_{i(\beta)}'$ 份可恢复成重复表项。按分量 $j$ 加完 $R_j$ 行，便有
$$
                       C L=h\,{\rm Id}-R k^{\mathsf T}.       \tag{706a}
$$

## G706b　逆式及整数限制

由 (703)、(706a)，
$$
      \boxed{\quad C^{-1}=\frac1h
                     \left(L+\frac{k k^{\mathsf T}}w\right).\quad} \tag{706b}
$$
事实上左乘 $C$ 就得单位矩阵。$L$ 半正定且核恰为 $\mathbb R R$，因为
$$
        v^{\mathsf T} L v=\sum_{i<j}R_iR_jP_{ij}
                           (v_i/R_i-v_j/R_j)^2 ,
$$
异分量的 $P_{ij}$ 全正。又 $k^{\mathsf T}R=h$，故 $C$ 正定。此处只求逆一次，无需预设任一接触矩阵可逆。

特别有
$$
             w(C^{-1})_{ij}=(k_i k_j-wP_{ij})/h
                          \in\mathbb Z\qquad(i\ne j) .        \tag{706c}
$$
最后用 (703a)。若只有一个分量，$L=0$，(706b) 与 (701b) 一致，不能由它单独推出 (702)。
