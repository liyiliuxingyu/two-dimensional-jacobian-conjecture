# 低重根的最大首幂与平均值

## G7418a　最大首幂严格超过带权平均

对 $a\in J$，在各个有限末组上取原线为中心零，令 $d_i$ 是非原线中心的最高极指数。[G6919](../simple-directions-20270101/verticalends103.md) 的原线高度为零，故
$$
                      3j_a=\sum_{i\ne0}m_i d_i,\qquad
                      \sum_i m_i=3k .
$$
每个中心分开计算，已包括全部共轭。原线质量非零，每个 $d_i\le d_a$，于是 $k d_a>j_a$。故
$$
           e_a=\lfloor k d_a\rfloor-j_a\ge0,\qquad
              \operatorname{ord}_a V\ge1-e_a .
$$
这里的 $e_a$ 仅为最大极指数与首根重数差给出的整数，不是轴的分歧指数。

## G7418b　分母和零点的预算

设 $\mathcal Z=\{a\in J:e_a=0\}$，$\mathcal P_0=\{a\in J:e_a\ge2\}$，并写
$$
                      B_V=\sum_{a\in\mathcal P_0}(e_a-1).
$$
$V$ 不恒为零，因为它在每个高重根都非零。清去可能的极点后所得多项式次数至多 $1+B_V$，在每个 $\mathcal Z$ 点至少有单零。因此
$$
                            |\mathcal Z|\le1+B_V .
$$
这个估计没有用 $W$ 的正则性。若所有 $e_a=0$，则 $J$ 只有一处，且 $V$ 为该点一次因子的非零倍数。
