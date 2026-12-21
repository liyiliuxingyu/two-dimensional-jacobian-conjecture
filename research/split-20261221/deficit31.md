# 由所有极组同时计算次数缺额

## G663a　按底值加总

再次只要求 G660 的一般假设。设 $\Gamma$ 为所有极组给出的常数 $\gamma$ 的集合。对有限底值 $b$ 定义
$$
 \begin{aligned}
       M_b&=\frac1h \sum_{\gamma_\alpha=b} m_\alpha\sigma_\alpha,\\
       n_b&=\frac{pq}{h} \sum_{\gamma_\alpha=b}m_\alpha\lambda_\alpha,
       \qquad
       N_b=\sum_{C\subset\{t=b\}} h_C K_C .
 \end{aligned}                                                \tag{663}
$$
$h_C$ 是 $t$ 纤维的重数，包括可能的有限真轴。此处 $M_b$ 的含义与 G244c 的极阶和不同，后者在本章记为 $n_b$。则
$$
 \begin{gathered}
       M_b+N_b=B_t,\qquad N_b\ge1,\qquad
       M_b,n_b\in\mathbb Z_{\ge0},\qquad\sum_b n_b=n ,\\
       (a_b-B_t)M_b\ge\frac{S B_t-1}{pq}\,n_b .               \tag{663a}
 \end{gathered}
$$
其中 $a_b=\operatorname{ord}_b P$。

取一般 $U=s$。在原源完备纤维上，$V$ 有极点的分支全部来自 $\Phi$ 的单根，按 $\theta$ 作 Puiseux 计数，每组 $qm_\alpha$ 个根。见 G504、G512a，这部分与 $H$ 无关。一般纤维的各端如有重复的开根，按 $\theta$ 而非局部参数取阶恰好消去重复数。由 (660) 在该组的根上 $t-b$ 的零阶为 $\sigma_\alpha$，这里取 $b=\gamma_\alpha$。因为首项系数为常数，专门到任一单根也不消失。$V$ 的极阶为 $p\lambda_\alpha$。故按 $b$ 加总，两个和分别为 $qhM_b$ 与 $hn_b$。

原源一般截面到中间完备截面的次数合计为 $h$，可在支配的开集上计数后使用完备曲线的拉回次数公式。于是 $n_b$ 为整数，且在中间曲线上 $V$ 有极点处的 $t-b$ 零阶总和为 $q M_b$。其余零点位于有限正规化上，贡献 $qN_b$，由 (661a) 以及一般 $U$ 的横截性得出。总次数是 $qB_t$，即得第一式与 $M_b$ 的整数性。$t$ 在 $X^\circ$ 上满，所以 $N_b\ge1$。最后按权 $m_\alpha/h$ 加总 (660a)。

## G663b　高重根的数目

$\Gamma$ 恰是 $P$ 的重数大于 $B_t$ 的根集合。一个方向由 (660a)，另一个方向是 [G246b](../rulings-20261219/norm18.md) 的 (246b)，其中使用 $U$ 首系数 $P^q$ 的重数及 $q B_t$。总和还给出
$$
       \sum_{b\in\Gamma} (a_b-B_t)
             \ \ge\ \frac{(S B_t-1)n}{pq(B_t-1)} .           \tag{663b}
$$
这里 $B_t>1$，因为有极组且任一对应的 $M_b\ge1$。各 $b$ 的缺额还可由固定一般 $V$ 而非 $U$ 独立计算，将 $qm_\alpha$ 改成 $pm_\alpha$，有限处为 $pN_b$，得到同一结论。
