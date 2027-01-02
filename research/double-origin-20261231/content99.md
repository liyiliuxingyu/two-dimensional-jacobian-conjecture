# 纯横向内容恰能消去多少

## G6550a　最低次与下一项

记 $s=\operatorname{ord}_{X=0}\gamma$，常数项非零时 $s=0$。写 $\gamma_s=[X^s]\gamma\ne0$。G6547 给 $0\le s<a$。直接由 G6549，
$$
 \delta=\min(2s,a)\qquad
        \text{除非}\quad 2s=a,\quad c\gamma_s^2=2 .
$$
在例外情形，若下一非零项的次数为 $j$，则 $s<j\le a-1$，$G$ 在 $X^{s+j}$ 的系数为 $2c\gamma_s\gamma_j$，而此前系数皆零。故 $\delta=s+j$。

若没有下一项，则 $\gamma=\gamma_s X^s$。G6547b 给 $\gcd(a,s)=1$，于是 $a=2,s=1$。这时 $X^4$ 的系数含 $2c\gamma_1 C_* y$，不恒零，故 $\delta=4=2a$。

## G6550b　逐项核对分母与次数

现在明确有 $\delta\le2a$，故 $a$ 号系数的分子所含 $X^{2a}$ 可以完全消去纯横向内容。这也在该模型独立复核了 [G6338](../conjugate-traces-20261231/noverticalline96.md)。由 $\deg\gamma\le a-1$，$G$ 的 $X$ 最高次 $3a+2$ 只由 $2\lambda C_*^2 X^{3a+2}y^2$ 给出。因此
$$
                 \deg_y\Delta_F=2,\qquad
                    \deg_X\Delta_F=3a+2-\delta\ge a+2 .
$$
取等恰好是 $a=2,\ \gamma=\gamma_1 X,\ c\gamma_1^2=2$。这给 [G6365](../conjugate-traces-20261231/componentcost96.md) 下界在本模型中取等所必需的全部数值条件，尚无实际 Keller 对。
