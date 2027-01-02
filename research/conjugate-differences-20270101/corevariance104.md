# 高层中必须留下多少有序根对

## G6958a　转成单个区间上的平均数

在 $H_*<t<E_j$，G6955 的 $q(t)$ 至少计入 $Q$ 中仍有 $E_b\ge t$ 的每个单位各 $u$ 次。若截点恰好位于一个多重末组内，只选取相应数量的根即可。令
$$
        \overline q=\frac1\Delta\int_{H_*}^{E_j}q(t)\,dt,\qquad
        L=\frac{11uK}{15}.
$$
由 G6957b，
$$
                         \overline q\ge L>1 .
$$
该平均数没有包含 $E_j$ 以上的可能额外高度。

## G6958b　用平方的非负性

在这个区间积分 $(q(t)-\overline q)^2$，得
$$
 \begin{aligned}
     \int_{H_*}^\infty q(t)(q(t)-1)\,dt
       &\ge\Delta\,\overline q(\overline q-1)\\
       &\ge\Delta L(L-1).
 \end{aligned}
$$
第一步在区间外只用 $q(t)$ 为非负整数，故乘积非负。第二步用 $z(z-1)$ 在 $z\ge1$ 单调。这样只需一个高度的平均根数，不要求选出的 $K$ 个单位各自保持某个统一的严格下界。
