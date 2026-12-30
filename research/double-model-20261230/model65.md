# 用同一个二形式检验每张图

## G3809a　设定最高权

取 $z^2=D(V,h)$ 生成二次域，$D$ 是平方自由多项式。置
$$
                 \eta=\frac{dV\wedge dh}{z},\qquad
                 \tau=\eta/\omega,\qquad
                 d_*=\deg_{(q,1)}D .
$$
设 $D_*$ 是最高权部分，写成
$$
                 D_*=h^{d_*}A(V/h^q),\qquad b=\deg A .
$$
所以 $d_*\ge qb$。$A$ 不恒为零。不能预设它无重根。称 $G$ 为一般 $V$ 曲线的完备亏格。

有限 $V,h$ 平面的二次正规化在余维一有无零无极形式 $\eta$。由 [G3806](../split-scales-20261230/quadratic64.md)，$\eta$ 在 $Z$ 上的 Weil 除子为 $\sum_E\nu_E E$，$E$ 只取 $(V,h)$ 收缩的分量。它们处于有限多个特殊 $V$ 值，且只遇短截面。至少有一个 $\nu_E\ne0$。这个说法涉及 $Z$ 上的全部分量，不能用一条柱线是否接触分量来代替。

## G3809b　回到一个终式图

取 $S=p+q$，统一改写自由变量为 $X$。上卷 [G3803](../split-scales-20261230/monomial64.md) 给
$$
 \begin{aligned}
   t-c&=s^{-gd},\qquad (t-c)v=P(s^{-g})+s^{Sl}X,\\
   U&=s^{pl}(H_1(X)+O(s^{-1})),\\
   V&=s^{ql}(H_2(X)+O(s^{-1})),\\
   h&=s^l(L(X)+O(s^{-1})),\qquad L(X)=\lambda X^M,\quad\lambda\ne0 .
 \end{aligned}
$$
$d$ 是最小截断分母。$H_2$ 的根全为单根，$H_1$ 在这些根处不消失。下一节的比较完全在有限 $X$ 上进行。
