# 随深度变化的斜率

## G4587a　剥去一位的规则

采用 [G4459](../digit-edges-20261230/front73.md)、[G4462](../digit-edges-20261230/restore73.md) 的两族下边。记
$$
 \begin{gathered}
   P_j=\pi^j,\quad D_j=(P_j-1)/(\pi-1),\quad g=(\pi-1)/2 ,\\
   N_j=\lfloor n/P_j\rfloor,\quad n_j=N_j\bmod\pi
               =2c_j+\delta_j,\qquad \delta_j\in\{0,1\},\qquad h_j=g+\delta_j .
 \end{gathered}
$$
当前边来自 $i\ge1$，其斜率和最简分母分别是
$$
   (\sigma,e)=(D_i/P_i,P_i)\quad\text{或}\quad
                 ((h_iD_i+1)/(h_iP_i),h_iP_i) .
$$
置 $\sigma_j=P_j\sigma-D_j$。则 $\sigma_0=\sigma,\ \sigma_{j+1}=\pi\sigma_j-1$。在 $j=i$ 得零或 $1/h_i$。对 $0\le j<i$，
$$
          1/\pi\le\sigma_j\le(\pi+1)/(\pi(\pi-1)).
$$

## G4587b　要保留的总精度

记
$$
    \mu_j=1-h_j\sigma_j,\qquad
              a=\sum_{j<i}\mu_j,\qquad S=\sum_{j<i} h_j P_j .
$$
各 $\mu_j>0$，见 [G4470](../digit-edges-20261230/ones73.md) 的同一估计。下文证明在精度 $a$ 以下，G4586 需要的所有指数都严格落于
$$
                              -S<r<P_i-S .
$$
端点相差 $P_i\le e$，故这个开区间中的整数满足 G4586b 的要求。保留开端点是必要的。下文 $r$ 只指 Laurent 指数。
