# 一个雅可比因子整除平移后的开根多项式

## G3096a　整个子代数的公因子

由 $Z T_1=P_2(G)$，G3078a 的逐因子论证给出 $Z\mid [Z,G]$。令
$$
              L_*=[Z,G]/Z\in\mathbb C[x,y] .
$$
将 (3093) 分别与 $Z,G$ 作外积，在整环中约去 $Z$，得
$$
    [Z,G]=ZL_*,\quad [Z,T_1]=P_2'(G)L_*,\quad
                                [G,T_1]=T_1 L_* .
$$
由乘积法则，$\mathcal A$ 中任意两元素的括号都在 $L_*\mathcal A$。再对 (3095a) 的左侧与 $V$ 作外积，
$$
        Z-\lambda=[(Z-\lambda)U,V]-U[Z,V].
$$
因此 $L_*$ 非零且整除 $Z-\lambda$。商在 $\mathcal A+U\mathcal A$，故所有有限值组上有界。

## G3096b　转到第一边

在每个高重根，G3091 的 $P_*$ 因 $t=n$ 为非零常数 $\tau$。以 $X,T$ 为变量，$dx\wedge dy=X^{-3}dX\wedge dT$。写 $A=\sigma S^5 N,\ B_*= \tau S^3N$。则
$$
 \begin{aligned}
   L_* &= (2A'B_*-3AB_*')/A+O(X)\\
       &=\tau S^2(S'N-SN')+O(X).
 \end{aligned}
$$
括号内的多项式在任一 $S$ 或 $N$ 的根处均不为零，因为两者无重根且互素。特别首式非零。由 G3096a，商 $(Z-\lambda)/L_*$ 是平面多项式。在等式两边比较最低 $X$ 次数的系数，故这个首多项式整除 $\sigma S^5N$。从而 $S'N-SN'$ 必为非零常数。
