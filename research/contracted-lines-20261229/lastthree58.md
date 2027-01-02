# 只有一个低权共同根的两种分配

## G3261a　次数约束迫使等号

由 (3260b)，$R$ 中不能有任何达到 $d$ 的单项。因此 $\mathcal P$ 的唯一根上 $A$ 的重数正好为 $g$，并且每个 $\mathcal Q$ 点都满足 $e_\lambda=0$。不然 $d-q_\lambda+e_\lambda q_\lambda\ge d$。

因 $g<n$ 且 $r_*=0$，$\mathcal Q$ 非空。令 $K_Q$ 为 $B$ 在该集合的总重数。由 G3256b 的等号，有
$$
          n-g=(1-b/v)K_Q,\qquad
          \sum_{\mathcal Q}q_\lambda=K_Q d/v,\qquad
          u p_v=(K_Q-g)d+v q_f .                            \tag{3261}
$$
若 $n-g=1$，则 $A/C$ 是分式线性参数，G3172 立即排除。故 $n-g\ge2$。

## G3261b　若两个根都属于第二组

若 $z_Q=2$，则 $K_Q=n$，$q_f=0$。若 $u\ge2$，则 $(u-1)p_v=(u-1)(n-g)d/u\ge d$，与 (3260b) 矛盾。若 $u=1$，则 $g=1$，因为接触阶 $u/g$ 是正整数。因此 $g=bn/v$ 给 $v=bn\ge n$。于是 $\sum_{\mathcal Q}(d-q_\lambda)=2d-nd/v\ge d$，仍然矛盾。
