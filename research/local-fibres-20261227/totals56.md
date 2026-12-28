# 节点对末端总量的两个恒等式

## G3028a　分别用正部与带符号和

写 $\Delta=A_c-B$，在每个分裂节点记其入段的正整数为 $J(N)$。由 G3004 至 G3007，
$$
 \begin{aligned}
  \Delta-K_c
    &=\sum_{N\in\mathcal N}\big(J(N)-P_*(N)\big),\\
  \Delta-K_c+\sum_{A\in\mathcal L_-}(-J_A)
    &=\sum_{N\in\mathcal N} C_N^{\rm cut}.
 \end{aligned}                                                  \tag{3028}
$$
第一式只把正方向接下去。第二式把负叶子的有符号贡献也保存。逐节点的两式之差，正好是该处所有实际负后继的 $-J_i$ 之和。$L=0$ 时没有额外的 $-J_0$。

## G3028b　几种严格下界

$J(N)-P_*(N)$ 是 $\lambda_N$ 的正倍数，因为每个 $J_i$ 都被 $\lambda_N$ 整除。因此
$$
   \sum_N \lambda_N\le \Delta-K_c,\qquad
   \sum_N C_N^{\rm cut}\le \beta_c N_c,\qquad
   \sum_N(\lambda_N g_N+Z_N)\le\beta_c\gamma_c .
$$
分裂点越多，需要分配的 $\Delta-K_c$ 至少按各自的公因数增长。$Z_N>0$ 或 $g_N>0$ 的节点还要消耗亏格。这些都是必要条件。若只按所有下标的分母链计数，处在不同路径但指数相同的真分裂只出现一次。此处逐节点计数，每个节点仍有独立贡献。
