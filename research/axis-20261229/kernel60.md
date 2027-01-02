# 不要求内部群交换的全群公式

## G3449a　独立交换子和总和核

把 $\mathcal D^{\rm ab}=\mathcal D/[\mathcal D,\mathcal D]$ 写成加法群，记 $f$ 的像为 $\bar f$。对任意两个边置换 $f,g$，由 G3448 取支撑在第一、二块的 $(f,f^{-1})$ 和第一、三块的 $(g,g^{-1})$。交换子只在第一块给出 $[f,g]$。在第一块上还可用任意生成元共轭，因此 $G$ 含在这一块独立作用的整个导群。确实生成元两两交换子的正规闭包作商后群已交换。换位到其他位置即得
$$
                   [\mathcal D,\mathcal D]^{M_0}\le G.
$$

模去这个直积，G3448 的成对元素在任意两位置给出 $\bar f,-\bar f$。它们生成所有总和为零的向量，因为每个位置均可用末位置补偿。故 $G$ 包含 $\mathcal D^{M_0}$ 中全部满足 $\sum_i\bar f_i=0$ 的元素。

## G3449b　由各像经线读出最后的条件

对每条目标像的正向一般经线 $\tau$，记
$$
    \omega_\tau=\sum_i\bar f_i(\tau),\qquad
    \eta_\tau=\operatorname{par}(\tau^{\rm blk})\in\mathbb Z/2 .
$$
取这些对在 $\mathcal D^{\rm ab}\times\mathbb Z/2$ 中生成的子群 $\Lambda$。沿块轮换求一次完整回程，取其在交换化中的像，再对轮换求和，也得到 $\omega_\tau$。这避免在块轮换上重复计数。

总和与奇偶性的组合为整个半直积上的同态。其核已由 G3448b 与本节第一部分包含于 $G$。由 G3415a 全群由这些经线的共轭生成，故
$$
 G=\left\{(f,\sigma)\in\mathcal D^{M_0}\rtimes S_{M_0}:
          \left(\sum_i\bar f_i,\operatorname{par}\sigma\right)
                                         \in\Lambda\right\}. \tag{3449}
$$
若 $b_\circ=1$，这退回 G3445。内部群循环时与 [G355](../orbits-20261220/wind21.md) 的位移公式相容。这里不预设剩余扩张由开根产生，尚需从几何求出 $\mathcal D$ 和 $\Lambda$。
