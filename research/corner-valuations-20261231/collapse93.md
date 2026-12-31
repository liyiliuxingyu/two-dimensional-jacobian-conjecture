# 只剩一项线性损失

## G6118a　片数倒数相消

引入 $H_0=B_1$。由 G6068 或 G6069，
$$
   B_i=H_i(1+M_iD_i)=H_{i-1}(1+M_iD_{i-1}),\quad
                   E=H_r(1+D_r).
$$
因此 $\mu_i=M_i(D_i-D_{i-1})/B_i=1/H_i-1/H_{i-1}>0$。代入 G6117，
$$
 \begin{aligned}
   \mathcal A&=(M-1)\big((M-2)\mathcal C-2/B_1\big),\\
   \mathcal C&=\frac1{(E-1)H_r}
      -\frac1{(E-1)^2}\sum_i\mu_i
             \left(\delta_i-1+\frac{(E-\delta_i)^2}{B_i-\delta_i}\right).
 \end{aligned}
$$
因为一次项中各倒数之差只留下 $1/B_1$。无分裂也按 $H_0=E$ 使用。

## G6118b　正数表达

用
$$
  (E-1)-(\delta-1)-(E-\delta)^2/(b-\delta)
                       =(E-\delta)(b-E)/(b-\delta)
$$
得
$$
       \mathcal C=\frac1{(E-1)B_1}+
           \sum_i\frac{\mu_i(E-\delta_i)(B_i-E)}
                          {(E-1)^2(B_i-\delta_i)} .
$$
每一真节点 $B_i>E>\delta_i$。因此 $\mathcal C>0$。取更大的许可块长时，$(E-\delta)/(B_i-\delta)$ 严格下降，故对角允许值严格变小。这个改进使用已经确定的分块，不能任意增大 $\delta$。
