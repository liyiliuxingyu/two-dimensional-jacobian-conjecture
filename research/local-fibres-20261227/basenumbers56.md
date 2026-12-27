# 分母三的根数和首面轨道约束

## G3052a　每个底值的两种分类

对 G3050 的这一高重根，记 $t_c$ 为重数 $m$ 的正轨道数，$n_c$ 为负方向中无分歧标记的条数，含原线，$z_c$ 为横截四次的条数。则
$$
       t_c,n_c\ge1,\quad z_c\ge0,\qquad
       B=m t_c+L n_c+z_c ,
       \qquad L=1\Longrightarrow z_c=0 .
$$
有 $3\mid B$，因为 $\nu=2/(3L)$ 的分母是三。根段上
$$
       \beta_c=1,\quad \phi_c=\gcd(B,3L),\quad
       K_c=t_c(m+d),\quad H_c=t_c,\quad
                  \mathcal H_c=3z_c .
$$
首式由 G3024 和 $\lambda=1$，其他各式由 G3050、G3051。由 G3023 可得
$$
           2\gamma_c=2-\phi_c+
                          (3L-1)t_c+2L n_c+5 z_c-3L .          \tag{3052}
$$

## G3052b　首面有理函数

在 G3035 有 $s=2B/(3L)-1,\ v=t_c+n_c+z_c-1$，$T_0=L$。两列是
$$
  \mathcal P=\{(m+d)/L\}^{t_c},\qquad
  \mathcal Z=\{1\}^{n_c}\sqcup\{2\}^{z_c}\sqcup\{3\}^{s-v}.
$$
若 $L=2$，$m+d=2m-6$ 为偶数。由有一项一，$g=1$。球面存在条件在这些数据上没有额外次数损失。事实上 $D=\sum\mathcal Z\ge n_c+z_c+s-v=s+1-t_c$，真正的要求仍是
$$
             t_c(m+d)/L\ge s,\qquad s\ge v .
$$
特别若 $s=v$，则 $z_c\ge t_c-1$。这里只比较单独存在的首面，未断言给定的首多项式已符合微分方程。
