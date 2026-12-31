# 上下两层共同保留的盘

## G6208a　固定一条域塔

仍在复数域上设有 [G247](../rulings-20261219/rectangle18.md) 的矩形假想反例。目标坐标为 $U,V$，约简次数比为 $p:q$，$p>q>1$ 互素。令 $P=p+q$。记仿射目标在原域及中间域中的有限正规化为
$$
            \mathbb A^2_{x,y}\subset S\longrightarrow W
                                      \longrightarrow\mathbb A^2_{U,V},
            \qquad [S:W]=k,\quad [W:\mathbb A^2]=M>1 .
$$
方括号表示一般次数，$N=kM$。以下写 $S,W$ 表示两个覆盖，也可把 $S$ 改成任一介于原层和 $W$ 之间的非平凡层，直至明确再次使用原层坐标时为止。

置 $U=T^p,\ \Omega=UV$。取 [G5478](../extra-meridians-20261231/cutoff85.md) 的公共正幂支撑
$$
        P=\alpha_1>\cdots>\alpha_h>0,\qquad
             b_i=\operatorname{lcm}_{t\le i}\operatorname{den}(\alpha_t).
$$
$j$ 为 $W$ 的真分歧像保留到的最大下标，$j^+$ 为 $S$ 的相应下标。下层的真分歧像在上层必仍真分歧，由经线在片上的投影可知，故 $j\le j^+$。

## G6208b　活动集的定义

取 $i\le j$，在固定首相位选择一份前 $i$ 项和 $D_i$，取盘
$$
                       |\Omega-D_i|\le\epsilon |T|^{\alpha_i}.
$$
按 [G6188](../residual-sheets-20261231/suffixtransport94.md) 先选小正数 $\epsilon$，再取充分大的 $|T|$。删去上层所有分歧高度，以同一盘边基点取两层标号。下层可填回普通穿孔，不改变置换群。某片若被盘群至少一个元素移动，就称为活动片。其余片逐片固定。
