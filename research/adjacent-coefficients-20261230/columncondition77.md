# 列满秩的具体含义

## G4811a　把幂向量放宽

写 $C=\sum_{j=0}^J\mu^j C_j(x)$。用任意 $v=(v_0,\ldots,v_J)\in\mathbb C^{J+1}$ 置
$$
       C_v=\sum_j v_j C_j,\qquad
       \tau_v=\frac{2(L-N-b)}{L-b}[C_v]_0,\qquad E_v=C_v-\tau_v .
$$
分母充分大时非零。$\tau_v$ 由 G4810 最后一组等式的 $l=0$ 行解出。把 $C_v=E_v+\tau_v$ 代回，得到线性系统
$$
\begin{split}
   2(L-N-l)[F^0 E_v]_l-2b[s^2 E_v]_l
             &=\tau_v[F^0+b s^2]_l ,\\
                        &0\le l\le M-N .
\end{split}
$$
这里用了 $2N-L=1$。真实解给出非零核向量 $(1,\mu,\ldots,\mu^J)$。该系统允许更一般的核向量。

## G4811b　反证的归一化

假定 G4808 所定子列有无穷多个秩亏情形。每次选择核向量使 $\max_j|v_j|=1$，再取子列使各 $v_j\to v_j^*$，仍有 $\max_j |v_j^*|=1$。以下全部极限均沿此子列。

目标是先用方程证明 $q^2\sum_{l=1}^{M-N}|[C_v]_l|\to0$。再从 $F$ 自身的极限证明这与 $v^*\ne0$ 不相容。
