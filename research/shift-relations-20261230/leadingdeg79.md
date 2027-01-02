# 每一列的无穷远次数

## G4951a　保留首系数的权

回到 [G4897](../sparse-root-scales-20261230/rankcriterion78.md)。写 $P=P_*,\ p=\deg P\ge1,\ e_i=\deg P_i$，以及 $b_i=\operatorname{lc}(P_i)/\operatorname{lc}(P)\ne0$。置
$$
             h_i=p-e_i,\qquad h_\nu=\sum_i h_i\nu_i .
$$
$h_i$ 允许为零或负数。对 $\delta_\eta\le2,\ |\eta|\le4$，由 [G4889](../sparse-root-scales-20261230/polynomialinverse78.md) 的常系数微分方程，求导降低次数，故
$$
     \frac{R_\eta}{R_0}
       =u^{-h_\eta}\left(
         \frac{4!}{(4-|\eta|)!\prod_i\eta_i!}
                  \frac{\prod_i b_i^{\eta_i}}{1-\delta_\eta/4}
                         +O(u^{-1})\right).
$$
该式包括 $\eta=0$。当 $|\eta|>4$，相应 $R_\eta$ 恒为零。

## G4951b　平方根的所有分拆具有相同的权

由 [G4893](../sparse-root-scales-20261230/extracolumn78.md)，提取 $T_\nu$ 时，每个分拆 $\eta^{(1)}+\cdots+\eta^{(j)}=\nu$ 中的指标均满足 $\delta_{\eta^{(i)}}\le2$，各个 $h$ 之和又固定为 $h_\nu$。因而
$$
       T_\nu(u)=u^{-h_\nu}
         \left(\prod_i b_i^{\nu_i}\,[z^\nu]S(z)+O(u^{-1})\right),
$$
其中 $S$ 取 G4942 的 $d_i=\delta_i$。由 G4949 首项非零。因此分子次数减分母次数恰为 $-h_\nu$。修正列 $T_\diamond=J_*/R_0$ 对应的权为 $2p$，也非零。
