# 真轴的权重与变化多项式

## G696a　求导只计实有的零点

在一张变化图上写 $J=1-N$，则
$$
   V=\chi(Y)+Y^J d(z)+O(Y^{J-1}),\qquad
    d\in\mathbb C[z],\quad d(c(t))=v_J(t),\quad \deg d=s.      \tag{696}
$$
换图时允许相应的旋转。因 $c(t)$ 超越，代回 $z=c(t)+O(Y^{-1})$ 保留首次非常数项，按 G245a 该项为 $v_J$。多项式性见 G694a，次数用 $v_J=-R/(N\lambda)$ 在 $\gamma$ 的有理极阶 $\nu$ 及 $\tau(z)-\gamma$ 在 $z=\infty$ 的零阶 $h$。具体地，可先把式子取 $N$ 次幂成为有理函数再比较。

因此
$$
                  \partial_z V=Y^J(d'(z)+O(Y^{-1})) .
$$
图上 $z$ 是固定一般 $U$ 曲线的坐标，$d'$ 的有限零点合计 $s-1$。由小圆计数，这些零点按重数逐个来自 $\partial_z V$ 的实际零点。反之所有有界的零点只可能趋向这些根。实际零点就是与真轴的交点，零阶为 $\lambda_i$。由 G695，落在变化图上的恰为 $t(D_i)\ne\gamma$ 的真轴点。

## G696b　精确等式

置 $S_\gamma=\sum_{t(D_i)=\gamma}\lambda_iK_i$。将全部变化图相加并约去 $q$ 得
$$
 \begin{gathered}
   \sum_{t(D_i)\ne\gamma}\lambda_i K_i=g(s-1),\qquad s\ge2,\\
       \boxed{\quad \nu B_t=gs=g+b_1+b_2+j-S_\gamma .\quad}   \tag{696a}
 \end{gathered}
$$
第一式右边为正，因为至少有极轴。第二式用 (655)。特别 (678b) 给出
$$
                         S_\gamma\le g+j-3 .
$$
(695)、(696a) 对 $ed=1$ 同样成立。此时的同伴图中可能还有 $\partial_z V$ 的零点，它们只属于 $S_\gamma$。不能再给它加上另一个 $s-1$。
