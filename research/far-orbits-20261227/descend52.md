# 轨道增长必须由像次数承担

## G2399a　要保存的三个条件

从最上方节点开始向下走。到达的节点 $v$ 要同时满足
$$
 \begin{gathered}
        d_c t_v\mid p_v,\qquad
        d_c t_v\mid f_i d_i\quad(i\text{ 在下方}),\\
     \operatorname{ord}_s d_i\ge\operatorname{ord}_s(d_c t_v)
          \quad(i\text{ 在下方},\ s\text{ 是 }t_v\text{ 的素因子}).
                                                               \tag{2399}
 \end{gathered}
$$
起点 $t_v=1$，由 $d_c$ 定义成立。记 $B_v=d_c t_v$。若 $l=1$，所有方向均固定，(2398) 中 $b_v\mid d$，所以对任意子节点 (2399) 仍成立。若 $l>1$ 且有 $\alpha_j=0$ 的方向，进入这个方向。此时 $t_j=t_v$，而所有其他方向都按长度 $l$ 成轨道，$M_v-M_j$ 是 $l B_v$ 的倍数。因 $d/b_v=k/l$，(2398) 仍保持 (2399)。

## G2399b　没有零方向时

余下 $l>1$ 且全部 $\alpha_j\ne0$。于是 $M_v=lM_*$，$M_*$ 是每轨道取一个代表后的总重，仍被 $B_v$ 整除。置
$$
               u=p_v-kM_*,\qquad G=b_v u .
$$
则 $u>0,\ B_v\mid u$。由 [G2286](../mixed-traces-20261227/separate51.md) 至少有一个方向的实际目标系数在 $S^{-1-d/G}$ 处非零。由 G2284，这个方向下每条末线在该阶均为非零值，故对它们对应的每条轴，
$$
                 G\mid d\,d_i,\qquad l u\mid k d_i .
$$
此处区分源上的方向系数 $\alpha_j$ 与目标展开的系数。前者全非零不保证后者全非零，只选有后者保证的一支。
