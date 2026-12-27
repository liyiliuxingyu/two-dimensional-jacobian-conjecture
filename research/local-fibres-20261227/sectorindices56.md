# 方向内部的整数

## G2979a　先计根

设 $C_i$ 在 $i=0$ 时为 $B_c$，其余为零。用底 $X$ 数 G2976 的根，按固定一般 $U$ 在 $X\to0$ 时的去向分类。置 $k_0=1,\ k_i=K$ 对 $i>0$，则
$$
 k_i M_i=C_i+\sum_{a'\in\mathcal E_i} r_{a'}h_{a'}
                  +\sum_{t\in\mathcal T_i}(A'_t/g_t)m_t .    \tag{2979}
$$
各项依据 G2886a，内部分组由 G2978 完成。$i>0$ 时每一项都能先除以 $K$。确实 $K\mid r_{a'}$，而 $K\mid A'_t/g_t$ 由 G2929 得到。零方向还满足
$$
             A'=\sum_{a'\in\mathcal E_0}s_{a'} h_{a'}
                       +\sum_{t\in\mathcal T_0}(b_t/g_t)m_t .
$$
因为非零方向对 $A_c$ 的贡献恰为它对 $B$ 贡献的 $R/K$ 倍，从 G2886a 减去即可。

## G2979b　局部因子

定义
$$
 \begin{aligned}
 B_i^\circ&=\gcd\big(\Phi_i,C_i,\{h_{a'}:a'\in\mathcal E_i\},
                                  \{m_t:t\in\mathcal T_i\}\big),\\
 K[i]&=\sum_{t\in\mathcal T_i}\ell_t,\qquad
 H[i]=\sum_{t\in\mathcal T_i}h_t^\partial,\qquad
 R[i]=\sum_{a'\in\mathcal E_i}(e_{a'}-1)h_{a'} .
 \end{aligned}
$$
这里 $B_i^\circ$ 记作正整数。由 G2923，$\beta_c\mid\lambda_0\mid\Phi_i$，故 $\beta_c\mid B_i^\circ$。零方向的最大公因数可省 $\Phi_0$，因为 (2979) 及其第二式已保证整除。非零方向先保留 $\Phi_i$ 中的 $W$ 条件。
