# 只规定四个最高系数

## G1605a　一次中心的代数命题

本卷先处理 [G1604](../remainders-20261222/next43.md) 的问题。记 $[P,Q]_{T,w}=P_TQ_w-P_wQ_T$，$O(w^b)$ 指在无穷的 Laurent 次数至多 $b$。令 $p\ge3$ 为奇整数，$N\ge6$，$h\in\{0,1,2\}$ 且 $2N-h>10$。考虑复多项式
$$
 \begin{aligned}
   P&=T^pD(w)+\cdots,\qquad Q=T^2H(w)+TF(w)+E(w),\\
   &\deg D=pN,\qquad \deg H=2N,\qquad D,H\ \text{首一},\\
   &\deg F\le2N,\qquad E-F^2/(4H)=O(w^h).
 \end{aligned}                                                \tag{1605}
$$
要求对 $r=0,1,2,3$，有
$$
       [T^{p+1-r}][P,Q]_{T,w}
        =\lambda\binom{p+1}r w^r+J_r(w),\qquad
                \deg J_r<r,\qquad\lambda\in\mathbb C^* .       \tag{1605a}
$$
特别 $J_0=0$。则这样的 $P,Q$ 不存在。两个次数参数相互独立，未指定行列式的低层。右边可以来自 $\lambda(T+w+c)^{p+1}$，也可以含有不能化成这种幂的低次项。

## G1605b　第一次整理

常数平移 $T$ 使 $\deg F<2N$，不改 (1605a) 的最高项或 (1605) 的有理函数。最高外积给
$$
                        pD H'-2D'H=\lambda .
$$
因此 $H$ 无重根。置 $Y=\sqrt H$ 为无穷端首一根。证明将构造同时满足两个线性微分方程、且与 $Y$ 高阶接触的形式级数。再看它与 $Y$ 的第一个差项。
