# 每一个正方向都能独立截取目标

## G2990a　取局部最高下标

设 $J_i>0$，由 G2988 可定义
$$
               \nu[i]=\max_{t\in\mathcal T_i}\tau_t(r_{1t})
                        \quad\text{且}\quad \nu[i]\ge l/B .
$$
沿用 G2932、G2937 的记号，取 $\nu[i]<\beta<p+q$ 并避开 $\Lambda$。在 $\Omega$ 线上按 G2876 取全部目标盘。这里 $\beta$ 可小于其他方向的最高下标。

在 G2976 切下的整个第 $i$ 方向计数，包含极点，还没有限于活动部分。每条切口的像距其前缀 $O_a(|Y|^l)$，故都在上述目标盘的内部。对盘外任意有限点，每条切口的绕数为零。由辐角原理，原像数为
$$
                     \sum_{t\in\mathcal T_i}\frac{pqm_tL_t}{g_t}.
                                                               \tag{2990}
$$
该式按 G2978 的极点分组，允许整个方向在切开后不连通。

## G2990b　盘外的终式解全留在方向内部

对本方向的每张图，G2876 至 G2878 在此截断仍适用。在其计数区域内有 $|w|\le C|s|^\delta$，$\delta$ 严格小于相邻边增量，$|s|\to\infty$ 一致，故 G2978b 的方向判别仍成立。

还须验证 $|X|<a^K|\varepsilon|^K$。按 $|s|$ 量权，取 $y$ 的宽度 $A'_t+(p+q)L_t+\delta$，$U$ 的最大极阶除以 $p$ 为 $L_t+m_t\delta$。让宽度增加到 $A'_t R/K$，该数严格增加，因为当前已有正斜率 $m_t$。增加后的数为 $A'_t W/K$，见下章。于是
$$
  L_t+m_t\delta<A'_t W/K,\qquad
  |X|=O(|Y|^{-BA'_t/(L_t+m_t\delta)})=o(|\varepsilon|^K).
$$
