# 用曲线极点的首项解释向量空间

## G3108a　坐标因子

继续设 $r>W$。对 $1\le e<m+W$，仍写 $k_e=\lceil pe/m\rceil,\ a_e=mk_e-pe$，取 $\Gamma_e$ 为 $\mathcal R_{k_e}$ 的 $s^{k_e}w^{a_e}$ 系数逐图除以 $\gamma_i^{k_e}$ 的像。对 $e>m$ 此为记号的延伸。在各 $P_i$ 选定 G3103b 的一个初值 $\eta_i$，即选定本地参数 $u$。则
$$
 \left\{\big([u^{-e}]_{P_i}f\big)_{i\in I}:f\in L(eD)\right\}
          =\operatorname{diag}(\gamma_i^{k_e}\eta_i^{a_e})\,\Gamma_e .
                                                               \tag{3108}
$$
确实 G3106 允许用 $\mathcal R_{k_e}$ 中的代表。由 $mk=pe+a$，在极阶 $e$ 上，不等式 $k\le k_e$ 和 $a\ge0$ 强制 $k=k_e,\ a=a_e$。没有更高极阶的项，所以 $\eta_i$ 的后继系数不会改变读数。由此
$$
 \dim\Gamma_e=\dim L(eD)-\dim L((e-1)D),\qquad
 \mathcal R_{k_e}/\mathcal R_{k_{e-1}}\simeq\Gamma_e .
$$
此法也直接说明 $k_{e-1}$ 与 $k_e$ 之间没有新的低次空间。对任意中间整数 $j$，$\mathcal R_j$ 的限制落在 $L((e-1)D)$，而低次代表唯一。

## G3108b　亏格的维数下界

令 $r_e=\dim\Gamma_e$。由 Riemann–Roch，任取 $1\le l<m+W$，
$$
          g_Z\ge\sum_{e=1}^l (t-r_e).
$$
当 $lt>2g_Z-2$ 时等号成立。每项非负，故对固定的 $\sum_i(e_i-1)h_i$，可由 G3105 限制最初若干个空间总共能少多少维。
