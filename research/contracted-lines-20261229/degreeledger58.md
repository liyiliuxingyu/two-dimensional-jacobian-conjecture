# 从两个方向计算同一个次数

## G3259a　以最低权式为基准

用 $T$ 表示 $B$ 的不同根数，$J_0$ 表示 $G$ 的不同根数，令 $\mathcal P$ 为 $G$ 的根集，$\mathcal Q$ 为 $A,B$ 共同根集。记 $z_Q=|\mathcal Q|$，$r_*$ 为 $A$ 在这两个集合以外的重数总和。由 G3258，下文只需处理 $T\ge2$。

记 $K=bq+(n-2)d-\deg S$。每个 $\mathcal Q$ 点对应 $Q$ 的一组分量，各取一次的总次数记为 $q_\lambda=d/t_\lambda$，沿用 G3256b 的 $e_\lambda$。剩余 $Q$ 分量总次数为 $q_f$，以接触阶加权的总次数为 $c\ge q_f$。类似 G3241b，有
$$
 \begin{aligned}
   K={}&(J_0+z_Q+r_*-2)d+c+\sum_{\mathcal Q} e_\lambda q_\lambda\\
       &+\sum_{\mathcal P}(r_\lambda-k_\lambda)d ,           \tag{3259}
 \end{aligned}
$$
其中在 $\mathcal P$ 上 $r_\lambda,k_\lambda$ 分别为 $A,G$ 的重数。事实上 $P$ 方向的每一组贡献 $-(k_\lambda-1)d$，这已含在右边。

## G3259b　以最高权式为基准

$\mathcal P$ 点对应的 $P$ 分量各取一次，总次数 $p_\lambda=k_\lambda d/u$。其余非常数斜率分量的总次数记为 $p_v$。设 $i$ 为 $B,C$ 在 $\theta$ 的共同阶，$\epsilon=\max(i-1,0)$。由 (3257) 精确计算，
$$
 \begin{aligned}
      K+x &=up+(T+J_0-2-g)d+\epsilon\tau\\
          &=u p_v+(T+J_0-2)d+\epsilon\tau .                  \tag{3259a}
 \end{aligned}
$$
这里 $D_G$ 无降次因子，$D_B$ 仅扣除 $\epsilon\tau$。第一式中的 $gd$ 等于 $u\sum p_\lambda$。
