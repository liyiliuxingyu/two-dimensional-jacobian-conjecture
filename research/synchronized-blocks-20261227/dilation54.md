# 局部权重的另一个守恒式

## G2677a　每条出边的放大数

仍在 G2676 的节点上，令 $P_j,B_j$ 为第 $j$ 个直接子方向的和，区分活动集 $\mathcal A$ 及其余集 $\mathcal D$。定义
$$
          R=1+\frac{xP}\sigma,\qquad
                     r_j=1+\frac{xP_j}\sigma .
$$
两者暂时为正有理数，且都至少一。因为 $\sum P_j=P$，由 (2676) 可化为
$$
               \sum_{j\in\mathcal A}r_j=sR,\qquad
                          \sum_j(r_j-1)=R-1 .                 \tag{2677}
$$
在活动出边上 $B_j=(H+wx)P_j+\sigma w$，其余出边 $B_j=H P_j$。故
$$
     1+\frac{x B_j}{\sigma H}=
              \begin{cases}
                (1+xw/H)r_j,&j\in\mathcal A,\\
                r_j,&j\in\mathcal D .
              \end{cases}                                     \tag{2677a}
$$

## G2677b　全树的超额

若 $L_I=\sum_{i\in I}t_i$，从根取权 $t$，沿活动边把所代表的指定叶数从 $M$ 分给 $a$ 个各重 $w$ 的方向。每个活动叶最后为一。因此
$$
      L_I-t=\sum_{v\text{ 活动真节点}}w_v(a_v-s_v).
$$
每一项都非负。结合 G2676，$z>0$ 时第一处活动真节点必有正贡献，因为进入的权为 $z$。于是严格增大必有 $L_I>t$。
