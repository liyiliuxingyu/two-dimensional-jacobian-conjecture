# 由一个最大公因数确定最后的分裂指数

## G2938a　上侧所有分母均须整除

令 $\beta$ 从上方趋于 $\nu_c$，选到两者之间没有其他非零下标。置 $d_c=d_>(\nu_c)$。本处的所有标记经过 $u$ 绕行均仍被保留，G2937 的 $p d_c$ 个盘循环传递。故
$$
                  d_c\mid B_c,\qquad
                  d_c\mid k_i^*\quad(i\in J_c).
$$
第二项按每个像的本原参数计数，不先乘 $d_i$。对任一 $t\to c$，由 G2858 的严格高项整除还有 $d_c\mid m_t,L_t$。因此 $d_c\mid\beta_c$。

另一方面，选达到最大值的终式。其相邻边是真分裂位置，由 G2932 与 G2936，$\nu_c\in\Lambda$ 且 $\beta_c\nu_c$ 不是整数。于是
$$
       \boxed{\quad
         \nu_c=\max\{\rho\in\Lambda:\ \beta_c\rho\notin\mathbb Z\}.
                       \quad}                                  \tag{2938}
$$
这是每个高重根独立的等式。各根共用 $\Lambda$，但 $\beta_c$ 可以不同。

## G2938b　几种等价输入

在 $\beta_c$ 的定义中把 $h_i$ 都改成 $k_i^*$，或再把全部 $L_t$ 也列入，所得 $\beta'_c$ 满足 $d_c\mid\beta'_c\mid\beta_c$，故用它代替 (2938) 右侧的 $\beta_c$ 不改变最大值。若 $\beta_c\mid\beta_{c'}$，则 $\nu_{c'}\le\nu_c$。对全部高重根求最大值，用 G2907、G255b 和 G2886，得到
$$
      \max_c\nu_c=\max\{\rho\in\Lambda:D_0\rho\notin\mathbb Z\}.
$$
左侧的 $c$ 只遍历高重根。
