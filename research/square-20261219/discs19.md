# 任意多层根组的多项式部分

## G276a　分离条件

现在离开短边五及平方系统。在特征零分数幂级数域中取变量 $z\to\infty$，记 $\lambda(f)$ 为最高 $z$ 指数，$\lambda(0)=-\infty$。可在一个公分母内工作。系数域可以包含独立的超越元。设
$$
   P(X)=c(z)\prod_i P_i(X),\qquad
     P_i(X)=\prod_{a=1}^{q m_i}(X-b_i-\beta_{ia}),
      \qquad \lambda(c)=q C ,
$$
其中 $q,m_i$ 为正整数，$\lambda(\beta_{ia})\le\rho_i$，且
$$
      d_{ij}=\lambda(b_i-b_j)>\max(\rho_i,\rho_j)
                           \qquad (i\ne j).
$$
不要求所有中心距离相等，因而允许多个共同前缀先后分裂。取
$$
     E_i=C+m_i\rho_i+\sum_{j\ne i}m_j d_{ij},\qquad
     W_l=[P^{l/q}]_{\ge0,X},\quad l\in\mathbb Z_{>0}.
$$
约定选定 $c^{1/q}$，其余首一因子关于 $X$ 在无穷按首一根展开。取 $X=b_i+z^{\rho_i}\xi$，$\xi$ 是自由变量。$E_i$ 是 $P$ 在这次代入的最高极阶除以 $q$，因为内组每个因子极阶 $\rho_i$，外组各为 $d_{ij}$。

对第 $i$ 组中任一 $\lambda(X-b_i)\le\rho_i$ 的点，有
$$
  \lambda(W_l(X))\le
      \max\left\{lE_i,\ \max_{j\ne i}(lE_j+\rho_j-d_{ij})\right\}.
                                                               \tag{276}
$$
空的最大值按负无穷处理。第二项专门控制从其他组投影产生的误差。它严格低于相应组的 $lE_j$，但并非先验低于 $lE_i$。

## G276b　先分主部再代入

每个 $P_i^{l/q}$ 在 $X-b_i$ 的无穷展开为
$$
    \sum_{h\ge0} c_{ih}(X-b_i)^{lm_i-h},\qquad
        c_{i0}=1,\quad \lambda(c_{ih})\le h\rho_i ,
$$
因为第 $h$ 项的系数是各 $\beta_{ia}$ 的 $h$ 次齐次多项式。乘积中取一项
$$
         G=c^{l/q}\prod_i c_{ih_i}(X-b_i)^{lm_i-h_i}.
$$
在 $b_i$ 处展开 $G$，记局部幂为 $e=lm_i-h_i+\sum_{j\ne i}n_j$，$n_j\ge0$ 为第 $j$ 因子的泰勒次数。相应系数的极阶加 $e\rho_i$ 至多
$$
 \begin{aligned}
  &lC+\sum_j h_j\rho_j+
         \sum_{j\ne i}(lm_j-h_j-n_j)d_{ij}+e\rho_i\\
  &\qquad =lE_i-\sum_{j\ne i}(h_j+n_j)(d_{ij}-\rho_j)
                       +\sum_{j\ne i}n_j(\rho_i-\rho_j)\\
  &\qquad =lE_i-\sum_{j\ne i}
                   \big(h_j(d_{ij}-\rho_j)+n_j(d_{ij}-\rho_i)\big)
     \le lE_i .
 \end{aligned}
$$
故在该组的闭圆盘内，减去 $b_i$ 处的主部后的正则级数各项均不超过 $lE_i$，且收敛，因所有外组距离严格大于 $\rho_i$。另一方面，第 $j$ 组的主部中 $(X-b_j)^{-k}$ 项的系数极阶至多 $lE_j+k\rho_j$。在第 $i$ 组代入时该项极阶至多 $lE_j+k(\rho_j-d_{ij})$，以 $k=1$ 为上界。

$G$ 的多项式部分等于 $G$ 减去所有有限主部。应用前段估计，再对 $\sum h_i\le l\sum m_i$ 的有限多项求和，即得 (276)。若 $X=b_i$ 正是主部的极点，先在该处去主部，正则部分照常取值。这一证明没有把局部负次级数在其发散处作数值代入。

## G276c　圆盘外的比较及格点加细

若 $\sigma_i=\lambda(X-b_i)>\rho_i$ 对所有组都成立，取由各首一因子同一展开确定的根，则
$$
       \lambda(P^{l/q}-W_l)\le\max_i(lE_i+\rho_i-\sigma_i).
                                                               \tag{276a}
$$
这是因为全部乘积项在此收敛，每增加一个 $h_i$ 至少损失 $\min(\sigma_i-\rho_i)>0$。截断到任一大总指标后，多项式部分不变，余下是各有限主部之和，估计与前面相同，再取极限即可。

还有一种不要求各根自身都在小分母域内的加细。若所有保持 $b_j$ 的级数旋转都保持 $P$ 及选定的首系数根，并置换整套分组和半径，$N_j$ 为 $b_j$ 的最小分母，则该组在所有保留项中合计的第 $k$ 阶主部系数属于分母 $N_j$ 的级数域。因此它的极阶至多
$$
                   \lfloor N_j(lE_j+k\rho_j)\rfloor/N_j .
$$
理由是取多项式部分时只按总指标截断，被旋转的项一起出现。等价地可把每组的根全取齐，$c_{jh}$ 只由该组的对称函数决定。若用这一格点上界，需单独核查旋转确实保全所选的首系数根。
