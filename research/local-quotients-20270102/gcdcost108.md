# 下降总量及严格等号条件

## G7296a　把各个子段的损失求和

设 $a_j=\gcd(\eta_v,B_j)$。若至多一个 $a_j<\eta_v$，则
$$
             \sum_j(\eta_v-a_j)=\eta_v-B_v .
$$
若至少有两个严格小于 $\eta_v$，则这两项之和已至少为 $\eta_v$，严格大于右端。由 G7295 自叶向上归纳，
$$
 \begin{aligned}
      T_v&=\Gamma_v-\eta_v+\sum_j T_j\\
         &\ge\Gamma_v-\eta_v+\sum_j(\Gamma_j-B_j)\\
         &\ge\Gamma_v-\eta_v+\sum_j(\eta_v-a_j)
                    \ge\Gamma_v-B_v .
 \end{aligned}
$$
起始为叶子的 $0=\Gamma_v-B_v$。由 G7294 立即恢复 $L_c/b_c\ge n+\gamma-2$。

## G7296b　取等时只有一个子段可能继续下降

若 $T_v=\Gamma_v-B_v$，则全部子树内部仍取等。若某个子段有 $T_j>0$，必有 $B_j<\Gamma_j$。由 G7295 的严格情况须 $\Gamma_j=\eta_v$，因此 $a_j=B_j<\eta_v$。这样的子段至多一个，若有则 $B_j=B_v$。

其他子段的 $T_j=0$，故其中每个真分裂均满足 $\Gamma=\eta$。G7291 说明它们只能在 $d\le1$ 发生。取等时还允许某些这样的分裂具有较大的 $H$。这里没有要求 $J<0$ 的子段本身必须终止。若把零尺度以下全部看成一条末段，可能错误删除存在的零组。
