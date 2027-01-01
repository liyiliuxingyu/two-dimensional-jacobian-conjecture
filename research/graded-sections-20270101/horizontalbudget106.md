# 所有水平缺失直线共用的整数

## G7125a　取整商和系数次数之差

仍用 $a_j$ 是常数来定义水平的 $L_j$。假定至少有一条。设
$$
       M=\sum_{O\in\mathcal Z}(a_O-1)d_O,\qquad
       T=\sum_{k:\ a_k\ {\text{真一次}}}p_k^*,\qquad
       \lambda_*=A_*-1+T-M .
$$
每条水平直线与所有非水平直线各交一次，平行的其他直线均不交。故对水平长点线，按 G7120、G7121 对全部 $p_0$ 求和得 $M=A_*-1+T$，即 $\lambda_*=0$。

对水平短点线，记 $k_j=d-\deg D_j$，$d=\lfloor s/R\rfloor$，由 G7122 有 $0\le k_j\le d$。G7124 给 $M=c\deg D_j+\kappa+T$。因 $s=dR+h,\ sc=RA_*-1$，故 $\kappa=A_*-1-dc$。于是
$$
                          \lambda_*=k_j c .
$$

## G7125b　所有权重同时服从同一差

若同有一条水平长点线，则每一水平短点线都必须有 $\deg D_j=d$。若 $\lambda_*>0$，则只有水平短点线，每条都要求 $c\mid\lambda_*$ 且
$$
                       c\le\lambda_*\le dc\le A_*-1 .
$$
这里的 $c=(RA_*-1)/s$ 是正整数，随轨道变化。$\lambda_*$ 与原分歧差 $\Delta$ 不同，本段的 $\Delta$ 一直为零。接下来用横坐标独立限制这些整数。
