# 按层加权的双边不等式

## G6149a　上界与下界使用同一模型

设 $c_{jl}$ 为 [G6112](../corner-valuations-20261231/matrixbase93.md) 中去掉 $w$ 后的系数，即
$$
         c_{jj}=C_j,\qquad
         c_{jl}=c_{lj}=C_j+\alpha_{j+1}/b_j\quad(j<l).
$$
令 $y_j=\sum_{i\in j}x_i f_i d_i$。G6148 中共同重数矩阵除以 $L$ 是 $Q^+$，故
$$
                D^2/L\le\frac1{M s}
                       \sum_{j,l}(M c_{jl}-F)y_j y_l .
$$
这里 $F$ 是 G6131 的正整数。对 $x_i$ 只在不同层之间变号时，同一层的数值交数仍可用 G6143b 从下方估计。

## G6149b　每一层取全部真轴

定义
$$
     D_j=\sum_{i\in j}(e_i-1)f_i d_i,\qquad
     T_j=\sum_{i\in j}(e_i-1)^2/e_i .
$$
不同层的高度在一以前已经分开，仿射部分不同轴亦不相交。取第 $j$ 层中 $x_i=t_j(e_i-1)$。G6143b 在 $\lambda=1$ 有 $h_i=1$，所以 $D^2/L\ge-\sum_j T_j t_j^2$。与上界合并得
$$
 \boxed{\quad
        \sum_{j,l}(F-M c_{jl}) D_j D_l\,t_j t_l
                      \le M s\sum_j T_j t_j^2 .\quad}
$$
对全部实系数成立。也可把每层再按轴交图的连通分支分行，对同层各行间仍用 $c_{jj}$。本式处理没有指定提升的真轴，包括正规化次数大于一、有限处有商点或单支奇性的情形。
