# 两个指数约分后分母不同时的素数检验

## G4359a　保留首项次数的缩放

在 G4351 下，取奇素数 $\pi\mid q$，$s=\operatorname{ord}_\pi q$。用 $\operatorname{ord}_\pi$ 表示有理数分子、分母中素因子 $\pi$ 的重数差，以零的阶为正无穷。令
$$
     u=\pi^s A,\quad u'=\pi^s A',\qquad x-1=\pi^s Z .
$$
$u$ 为 $\pi$ 进单位，因为 $qA=q(M+\epsilon)-p$ 与 $q$ 互素。$u'$ 为 $\pi$ 进整数。定义
$$
 \begin{aligned}
 G(Z)&=(C)_M H_M(A,C;\pi^s Z)\\
   &=\sum_{j=0}^M\binom Mj(C+j)_{M-j}
                    \prod_{i=0}^{j-1}(u+\pi^s i)\, Z^j .
 \end{aligned}
$$
所有系数都能模 $\pi$ 化简，最高系数是单位。以下只用分母不含 $\pi$ 的有理数环。

## G4359b　第二个多项式保持常数项

若 $\pi\mid p-i$，则 $\pi\mid u'$，此处 $i$ 为 G4351 的层指标。置 $T=H_M(A',C;\pi^s Z)$，不乘 $(C)_M$。第 $j$ 项系数的阶至少为
$$
                  j-\operatorname{ord}_\pi (C)_j ,
$$
因为分子含 $j$ 个可被 $\pi$ 整除的因子，而二项系数为整数。要与 $G$ 比较，不能只把两组未约分的二项和同时乘同一个阶乘再取模，那样第二组可能整体消失。
