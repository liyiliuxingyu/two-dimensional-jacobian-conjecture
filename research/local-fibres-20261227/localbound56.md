# 局部连通部分全都接到外圈

## G2896a　拓扑上的上界

令 $S_c=\mathcal A_u\cap x^{-1}(\Delta_c)$，称 $x^{-1}(\partial\Delta_c)$ 上的圈为外圈，$\partial\mathcal A_u$ 落在此处的圈为内圈。$S_c$ 是紧的带边界曲面，内外圈两两不交。其每一连通部分都有外圈。事实上，该部分在 $\mathcal A_u$ 的一个连通分量中。后者含有落在 $C$ 内部的点。取到该点的路径，在第一次离开 $\Delta_c$ 的内部前，路径在同一局部部分里，故触及外圈。路径若经过内圈也不破坏这个论证。

$u$ 绕一次大圆时，局部部分、内外圈与各轴点可以同时运输。由 G2883b 的向量场提升，只需在外圈增设相切条件，再保留 $x=c$ 上的原平面点。这些条件彼此分离，在相应的圈上 $x$ 无分歧，$x=c$ 上的根在大 $u$ 处都是单根。由于外圈传递，局部部分也必被传递置换。

## G2896b　计数

设 $a_c$ 为局部部分总数，则
$$
 a_c\mid p\phi_c,\quad a_c\mid pB_c,\quad
 a_c\mid p h_i\ (i\in J_c),\quad
 a_c\mid p h_t^\partial\ (t\to c).
$$
最后一项用每图每个盘有 $h_t^\partial/d$ 条内圈及 $pd$ 个盘，运输时保留图类。轴上与 $x=c$ 原直线上的点也分别被运输保持。各计数按传递性在局部部分上平均分配。因此
$$
    a_c\mid p\beta_c,\qquad
    \beta_c=\gcd\big(B_c,\{h_i:i\in J_c\},\{m_t:t\to c\}\big).     \tag{2896}
$$
两张表可以有空表，只要保留正整数 $B_c$。这里使用 $h_t^\partial\mid m_t$，还没有假定 $\beta_c\mid L_t$。
