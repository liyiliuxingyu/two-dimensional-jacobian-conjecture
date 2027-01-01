# 适用于任意短边的开根界

## G6924a　先对贡献相同的末组求和

令 $\Lambda_i$ 为 $0$ 和所有 $L_{ij}$ 中的最大值。由 G6898，每个 $F=f$ 根上的 $W_F$ 最高指数至多 $E_i+\Lambda_i$。按 G6923，对同一高重根有
$$
 \begin{aligned}
    \sum_i m_i\Lambda_i
       &\le\sum_{j}\sum_{i\in I_j}m_i L_{ij}\\
       &\le \frac{(B-S-1)^2}{B-2}\sum_j E_j\\
       &\le \frac{(B-S-1)^2}{B-2}\sum_j m_j E_j .
 \end{aligned}
$$
最后一步用 $m_j\ge1$，前面没有假定不同 $I_j$ 不交。于是对两族一般纤维都成立
$$
      d_F\le\lfloor X m/v\rfloor,\qquad
      X=\begin{cases}
       1 & B\le S+2,\\
       1+(B-S-1)^2/(B-2) & B>S+2 .
      \end{cases}
$$

## G6924b　保留实际极点数可再次加强

代回 G6913，得
$$
 \begin{aligned}
 u(H+2B)&\le 2(uB-1)\lfloor Xm/v\rfloor+m+a_F,\\
  uv(H+2B)&\le 2\big((uB-1)X+v\big)m .
 \end{aligned}
$$
当 $X>v$ 时，这一版本可能弱于直接用 $Z=G$。可用 $\min\{v,X\}$，其依据是两套生成函数都存在，不要求同一个函数同时达到两个上界。若已知实际的分组层级，直接以第一行之前的 $\Lambda_i$ 求和通常损失较小。
