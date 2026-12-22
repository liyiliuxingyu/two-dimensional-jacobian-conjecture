# 二次投影下的余式次数

## G1522a　独立的代数命题

设 $P,Q\in\mathbb C[X,Y]$，$[P,Q]=\kappa\ne0$，关于 $Y$ 的次数分别是 $(2a+1)B,2B$，$a\ge1,\ B>a+1$。设在 $Y=\infty$ 可开根，使
$$
 \begin{aligned}
     W&=[\sqrt Q]_{\ge0,Y}\in\mathbb C(X)[Y],\qquad R=Q-W^2,\\
     P&=L(Q)+\sum_{j=0}^a c_j Q^{j+1/2}
               +c_{-1}Q^{-1/2}+O_Y(-B-1) .
 \end{aligned}                                                \tag{1522}
$$
其中 $L$ 是常系数多项式，所有 $c_j$ 是常数且 $c_a\ne0$，余项关于 $Y$ 的最高次数至多 $-B-1$。则 $R\ne0$，且
$$
                     (a+2)\deg_Y R\ge2B .                     \tag{1522a}
$$
这里可以有 $X$ 分母。只要 $R$ 是复常数，$Q=W^2+R$ 的行列式就在 $\mathbb C(X)[Y]$ 中被非常数 $W$ 整除，故不可能。

## G1522b　保留一个负幂

减去 $L(Q)$，仍记为 $P$。置
$$
 \begin{aligned}
       T(w,u)&=\sum_{j=0}^a c_j\sum_{i=0}^j
                   \binom{j+1/2}i w^{2j+1-2i}u^i,\\
       \phi(u)&=c_{-1}+\sum_{j=0}^a c_j\binom{j+1/2}{j+1}u^{j+1}.
 \end{aligned}
$$
若 $d=\deg_Y R$ 违反 (1522a)，则有精确恒等式
$$
                        WG=\phi(R),\qquad G=P-T(W,R).
$$
确实在各项 $(W^2+R)^{j+1/2}$ 的二项展开中，乘 $W$ 后首次略去项次数为 $(j+2)d-2B<0$，以后依次再降 $2B-d$。负半次幂的首项乘 $W$ 给一，其余次数仍负。左减右为负次而又是关于 $Y$ 的多项式，必为零。$G$ 不为零，因为 $\phi$ 是 $a+1$ 次的常系数多项式，若 $\phi(R)=0$ 则 $R$ 是复常数。
