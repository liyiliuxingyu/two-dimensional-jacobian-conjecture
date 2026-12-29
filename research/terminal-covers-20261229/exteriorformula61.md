# 所有合格图上的盘外像

## G3500a　仅有总和与奇偶两种剩余量

将全部满足 (3489) 的图分成 $j$ 组。这里下标 $j$ 在组集上变化。沿 G3498 同时选定标号，每组用循环群 $C_j$。$H_{\rm out}$ 在这些图上的投影包含于
$$
            \mathcal W=\prod_j (C_j^{n_j}\rtimes S_{n_j}).
$$
在每组取总平移和标号置换的奇偶性，得到同态
$$
      \Xi:\mathcal W\longrightarrow\prod_j(C_j\times\mathbb Z/2).
$$
由 G3488 和 G3499，核的全部元素可由 $W$ 给出，而且能逐点固定未投影的图。

## G3500b　用两条经线生成

标号上零值、极值经线的轮换数分别记为 $c_{0j},c_{\infty j}$，长度一也计入。按 G3475 的缩短规则，
$$
            c_{0j}=\lceil pm_j/h_j\rceil,\qquad
               c_{\infty j}=\lceil qm_j/h_j\rceil .
$$
结合 G3482 与 G3497 得到精确的投影
$$
 \begin{aligned}
 \operatorname{pr}(H_{\rm out})
    &=\Xi^{-1}\langle v_0,v_\infty\rangle,\\
 (v_0)_j&=(pm_j\beta,\ n_j-c_{0j}),\\
 (v_\infty)_j&=(-qm_j\alpha,\ n_j-c_{\infty j}).
 \end{aligned}                                                \tag{3500}
$$
各坐标分别取余。这里总平移按每个标号一条箭头计算，未乘同组图数。两条经线给出的是两条跨组向量，因此一般不能把右边写成各单组像的直积。

若同时要读取未满足 (3489) 的图，可在 $\Xi$ 之外保留那些图的完整置换。此时取逆像时也须保留两条经线在那些图的坐标，理由仍是 $W$ 逐点固定它们。
