# 正行列式最后的共振

## G3120a　同一分量上的两个幂

在 G3119 中只余 $a=ke,\ c=(k+1)e$。由行列式知 $e=1$，但也可不使用这一步。置 $m=n-k>0$，写 $g=w^{k+1}g_*(w)$，其中
$$
                \deg g_*=m,\qquad g_*(0)=\frac{k}{k+1}l(-\theta)^m .
$$
再将 (3119) 代入 $Y=g(w)+w\gamma$，乘以 $Q^D$，除以 $P_0^{(k+1)e}$。在任一 $P_0$ 分量上，连同 (3119a) 有
$$
 \begin{aligned}
       P_1^a Q^\rho &= A_0+C Q^{m\delta},\\
       P_1^c &=t_0\big(A_0+\tfrac{k}{k+1}C Q^{m\delta}\big),
                    \qquad C=l t_0^k(-\theta)^m\ne0 .
 \end{aligned}                                                \tag{3120}
$$
两式是剩余函数域中的恒等式。分别取 $k+1,k$ 次幂消去 $P_1$，得到关于 $Q$ 的多项式恒等式
$$
   (A_0+C Q^{m\delta})^{k+1}
     =Q^{(k+1)\rho} t_0^k
          (A_0+\tfrac{k}{k+1}C Q^{m\delta})^k .
$$
当 $\rho>0$ 时常数项不同。当 $\rho=0$ 时次数不同。至此正行列式已排除。即使实际分量上没有 $Q=0$ 的点，也可以比较常数项，因为 $Q$ 是超越元。
