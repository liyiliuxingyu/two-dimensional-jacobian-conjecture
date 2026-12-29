# 原直线与有限轴合计

## G2129a　把直线作为重一的竖直分量

取低重根 $b$，把 $L_b=\{x=b\}$ 记为下标 $0$，令 $\mathcal D_b=\{0\}\cup J_b$。对它置
$$
     r_0=e_0=f_0=j_0=1,\quad s_0=0,\quad
               \Gamma_0=\pi(L_b),\quad w_i'=w(\Gamma_i).
$$
由 G2124，各像都有 $z=0$ 且 $w_i'\le h$，
$$
     \sum_{\mathcal D_b}r_i f_i w_i'=h,\qquad
     \sum_{\mathcal D_b}s_i f_i w_i'=\alpha_b .
$$
这部分亦见 [G471a、c](../widths-20261220/center25.md) 的局部证明，包括原直线占用一次的上界。这里要在相同的集合上同时算两种剩余阶数。

取任一 $z=0,\ w\le h$ 的匹配曲线 $\Gamma$。在 $S$ 上拉回 $\Gamma$，只保留普通分量，并再去掉 $L_b$。其与下标 $i\in\mathcal D_b$ 的有限交数记为 $F_i$。有
$$
 F_i=f_i\big(C_*w_i'w-\mathcal B(\Gamma_i,\Gamma)\big)
                         +\mathbf1_{\Gamma_i=\Gamma}/j_i .     \tag{2129}
$$
对边界轴由 G1969 与 (2127b) 得到。$L_b$ 在 $S$ 中闭，因为到目标有限，故与边界不交。对它自身也可直接在 $X$ 上算。异像时限制方程即可。同像时本支光滑，只计其余支与该支的交数，遍历所有参数共得 $2\delta_\Gamma$，正是式 (2129)。这一步用到了原线限制处处浸入。

## G2129b　各个零阶

取普通分量在 $t=\infty$ 上 $x(Q)=b$ 的点，略去 $L_b$，记为 $\mathcal Q_b$。它们均有 $y$ 极点，因为两坐标有界时 $u$ 有界。置
$$
 \zeta_b=\sum_{Q\in\mathcal Q_b}\operatorname{ord}_Q(x-b),\qquad
 \eta_b=\sum_{Q\in\mathcal Q_b}(-\operatorname{ord}_Q y).
$$
在普通分量的完备模型上，$x-b$ 取零和取极的次数相等。有限参数处零除子由 G364 的 $r_i$ 和原线的一次给出，故
$$
                       \zeta_b=n_\Gamma-\sum_{\mathcal D_b}r_i F_i .
$$
若含其余常值直线，两侧的相应贡献都是零。
