# 方向关联图给出亏格的精确余项

## G2984a　拼接

记 $\lambda=\lambda_0$。G2977 的各个首面截面作为一类顶点，G2978 的各个方向连通部分作为其他各类顶点。每条切口连结首面及其一侧的方向部分。该图有 $p\lambda+p\sum_i B_i^\circ$ 个顶点及 $p\sum_i\Phi_i$ 条边。按 G2980 的大圆运输，给每个方向选择一个起点落在编号零的首面上，再相容地开始方向部分的编号。于是第 $i$ 方向的第 $k$ 条边连
$$
               k\bmod p\lambda,\qquad k\bmod pB_i^\circ .
$$
图的连通部分数正好是 $p\beta_c$，也可直接由
$$
                    \gcd(\lambda,\{B_i^\circ\}_i)=\beta_c
$$
算出。此式来自 G2896、G2923 及 (2979) 的定义，因为 $\lambda$ 整除各 $\Phi_i$。

## G2984b　没有漏掉的把手

记图的一阶 Betti 数除以 $p$ 为 $Z_c^\circ$。沿切口拼回，外侧接入的领圈不改变亏格。因此
$$
 \begin{aligned}
  Z_c^\circ&=\beta_c-\lambda+\sum_i(\Phi_i-B_i^\circ)\ge0,\\
  \beta_c\gamma_c&=\lambda g_*+
          \sum_i B_i^\circ\gamma[i]+Z_c^\circ .               \tag{2984}
 \end{aligned}
$$
整个首面截面的 Euler 特征合计为 $-pvW$，由 $t$ 投影删 $v+2$ 个值计算。再用 $\sum_i J_i=\Delta_c^+-vW$ 把 (2983) 相加，亦可恢复 G2899。G2923 的亏格下界取等当且仅当每个方向部分亏格为零且关联图为森林。
