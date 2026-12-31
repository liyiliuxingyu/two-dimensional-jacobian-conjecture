# 支撑项两侧的整数变化

## G6229a　同一指数的多个分裂

取 $1/B<\nu<P$ 为支撑的一项。用 $\mathcal N_\nu$ 记在此分裂的全部节点。对于一个节点，用 $j_0/f$ 记源宽度，$W_0=j_0 M-fJ$，其中 $(M,J)$ 是入段的 $(M_E,J_E)$。沿 [G3005](../local-fibres-20261227/successors56.md)、[G3006](../local-fibres-20261227/positiveloss56.md) 写
$$
 \begin{gathered}
    \nu=j_0/W_0,\quad J=s W_0,\quad M\nu=1+fs,\quad s\ge v\ge1,\\
    M=L+f\sum_{t=1}^v\mu_t,\quad
    J_0=(j_0 L-W_0)/f,\qquad J_t=j_0\mu_t-W_0 .
 \end{gathered}
$$
$L=0$ 时 $J_0$ 为辅助负整数。$P_*=\sum_{t=0}^v\max(J_t,0)$。一条正段若横跨该指数且不分裂，其 $J_E$ 两侧不变。记这些段之和为 $C_{\rm pass}$。由 G6227，
$$
      C(\nu-)=C_{\rm pass}+\sum_{\mathcal N_\nu}J,\qquad
      C(\nu+)=C_{\rm pass}+\sum_{\mathcal N_\nu}P_* .
$$

## G6229b　严格下降的充要条件

每一节点都有 $J>P_*>0$，故沿指数增大的方向 $C$ 不增加，严格下降恰在有分裂的项。若 $\nu=\alpha_{i+1}$，则
$$
        b_{i+1}a_{i+1}^+-b_i a_i^+
                    =\sum_{\mathcal N_\nu}(J-P_*) .
$$
小盘群进入大盘给 $a_{i+1}^+\le a_i^+$，所以有分裂时必增长分母。若本处没有分裂，即使分母增长，也不可把片数的下降另算成 $C$ 的损失。
