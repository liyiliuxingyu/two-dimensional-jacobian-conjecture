# 交数计算需要检查哪些点

## G2794a　射影乘积中没有纤维分量

按各自次数齐次化 (2793)，记在 $\mathbb P^1_x\times\mathbb P^1_\lambda$ 上的曲线为 $B_0$。由于 $P_m$ 和 $(x-1)P_{m+1}$ 互素，有限 $x$ 的整条纤维不可能包含在内。$x=\infty$ 的限制为非零常数乘 $\lambda^h$，也不是分量。同理，有限 $\lambda\ne0$ 时 $x$ 的最高次系数非零，零值处有 $P_m$，无穷值处有 $(x-1)^h P_M$，没有任何 $\lambda$ 纤维分量。

在 $x\notin\{0,1,\infty\},\lambda\ne\infty$ 区域可用
$$
 \begin{aligned}
     F(x,\lambda)&=x^{-p}(x-1)^{m+1} J(x,\lambda)\\
        &=\int_1^x u^{-p-1}(1-u^q)^m
                         (1-\lambda(1-u^q))^h\,du,\\
     F_x&=x^{-p-1}(1-x^q)^m(1-\lambda(1-x^q))^h .
 \end{aligned}                                                 \tag{2794}
$$
故在这个区域内只有 $x^q=1$ 或 $\lambda(1-x^q)=1$ 可能出现奇点或 $\lambda$ 投影的分歧。

## G2794b　边界清单

有限 $x$ 处的 $\lambda=0$ 由 $P_m$ 的单根给出。$\lambda=\infty$ 且 $x\ne1$ 由 $P_M$ 的单根给出。$x=1$ 的有限 $\lambda$ 处 $J=P_m(1)\ne0$。由 $x^p I_j(x)$ 在零的常数项 $-1/p$ 得 $J(0,\lambda)$ 为非零常数乘 $(1-\lambda)^h$。因此余下须单独分析的位置为
$$
                 (1,\infty),\qquad(\infty,0),\qquad(0,1).
$$
