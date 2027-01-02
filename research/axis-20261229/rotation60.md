# 标记位置的旋转迫使哪些量保持不变

## G3408a　先由首个原函数限制旋转阶

继续 G3404，设 $N(\zeta u)=N(u)$，其中 $\zeta$ 为本原 $k$ 次单位根，$k>1$。于是 $k\mid n$。由 G3406b 的 $Y_0$，取 $A$ 为常数归一的 $Y_0/N$，有
$$
 A=N^{-1/3}+O(u^e),\qquad \deg A=e-n,\qquad
                       NA'+\tfrac13N'A=\kappa_0 u^{e-1}.
$$
这里 $\kappa_0\ne0$，也得到 $n\le e$。$A$ 的每个非零下标都被 $k$ 整除，因为 $e-n<e$。由其准确次数得 $k\mid e$。特别 $k$ 为奇数又与三互素，故 $k\ge5$。

同样地，[G3152](../projection-gap-20261228/companiongap57.md) 的 $T$ 是 $N^{1/3}$ 截到 $e-1$ 次，因 $a\ge1$。于是 $T$ 也不变。将其代入 $N\dot T-\tfrac13\dot N T=\kappa_1 u^e C$，得 $C$ 不变。这里 $T$ 的准确次数不必已知。

## G3408b　二次位移和负标记盘

由于 $N'(\zeta\lambda)=\zeta^{-1}N'(\lambda)$，根从 $\lambda$ 换为 $\zeta\lambda$ 时，位移 $A_\lambda$ 乘 $\zeta$，二次位移 $-(R-1)A_\lambda^2/\lambda$ 也乘 $\zeta$。代入
$$
        D(\lambda)=-N'(\lambda)B_\lambda
                   -\tfrac12N''(\lambda)A_\lambda^2-C'(\lambda)A_\lambda
$$
得 $D(\zeta\lambda)=D(\lambda)$。因 $\deg D<n$，$D$ 不变。这里 $B_\lambda$ 表示二次位移。

因此在 $v=0$ 的盘中，$u\mapsto\zeta u$ 确实将每个形如
$$
        u=\lambda+A_\lambda v+B_\lambda v^2+v^3 y
$$
的自由代入变为另一条负标记的自由代入。由 [G3151](../projection-gap-20261228/traceshift57.md)，改回 $x=v/u^R,\ g=1/u$ 后精确满足 $g=\lambda^{-1}+c_\lambda x+O(x^3)$。故 $F,G$ 及旋转后的两目标在每个这样的盘中同时有界。这里没有说整个目标映射保持不变。
