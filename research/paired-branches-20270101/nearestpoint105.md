# 预留点的最近邻不会损失严格性

## G7051a　分两类求插值分母

记各点之间的距离指数为 $s_{\alpha\beta}$，第 $i$ 组点的对角为 $\rho_i$。对新选中的 $\alpha\in I$，与预留点的距离指数和为 $k(a_c+E_i)$。所以全体插值点去掉自身后的距离和至少为
$$
                     k(a_c+E_i)+d a_c/B .
$$
对预留点 $\alpha$，其到其他预留点的和是 $k(a_c+E_i)-\rho_i$。在 $I$ 中选取使 $s_{\alpha\beta}$ 最小的一点 $\beta$。对每个 $\gamma\in I$ 且 $\gamma\ne\beta$，
$$
       s_{\beta\gamma}\le\max(s_{\beta\alpha},s_{\alpha\gamma})
                                  =s_{\alpha\gamma}.
$$
再补入 $s_{\alpha\beta}\ge\rho_i$，便得到同一下界。若 G7050 的选中行严格，这两类下界都严格。

## G7051b　首系数的严格消失

对 $D+1$ 个点用 Lagrange 插值，每个分子的极阶至多 $kE_i$，分母的极阶由上节给出。故在每个底值
$$
                    \operatorname{ord}_c b_D\ge D a_c/B ,
$$
若 $d>0$ 且有正组，则严格。在全部底值上求和，左侧为零，右侧为零，而由 $m=uv\sum_{c,i}m_i E_i>0$ 至少一处有正组。故 $d>0$ 不可能。若 $d=0$，处处取等，于是 $b_D$ 是 $a^k$ 的非零常数倍。

由此直接从全部圆盘界推出纵次最多 $kB$。证明无需所用的点本身来自 $F=f$，这使 $k$ 没有上限。
