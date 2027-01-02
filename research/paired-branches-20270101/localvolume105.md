# 各底值的整数指标

## G7038a　把局部上界当成一个格

记 $M_c(k)$ 为 $\mathbb C((w^{-1}))^n$ 内满足 G7032 的真低次条件的系数向量。G7036 至 G7037 给出它在局部正则环上的自由基。记任一基相对于单项式基的行列式极阶为 $\delta_c(k)$，换基矩阵行列式为单位，故与选择无关。

设 $T_O(k)=k m_O-2\sum_{h=1}^{k m_O}\{h r_O\rho_O\}$。由 G7036b 和 G7037b，
$$
\begin{aligned}
 2\delta_c(k)={}&2k^2 B\nu(a)+2k^2\sum_{i<j}m_i m_j d_{ij}\\
 &+\sum_i k m_i(km_i+1)\rho_i\\
 &-\sum_O\big(k m_O r_O-T_O(k)\big).
\end{aligned}
$$
普通有限点给零。所有轨道相关记号均只在所属底值上使用。

## G7038b　按末组高度压缩

由 G7032 的 $E_i$ 等式，得到
$$
\begin{aligned}
  2\delta_c(k)={}&k^2\left(B\nu(a)+\sum_i m_i E_i\right)\\
                 &+k\sum_i m_i(\rho_i-1)+\sum_O T_O(k).
\end{aligned}
$$
右侧虽然由分数幂计算，必为偶整数，因为已经用 G7037 的共轭基下降到底域。只有在同一底值内的 $i$ 才能在此式中相加。对所有底值求和时，普通点的两项互相抵消，要整项求和。
