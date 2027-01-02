# 所有高重根方向都至少贡献一个纵次

## G7256a　与上卷的方向模数合并

由 G7248、G7255，$g_c/b_c=\gamma\ge2$，故 $g_c\ge2b_c$。按 [G7240](../balanced-disks-20270101/regional107.md)，
$$
            L_c=B_0+(g_c-2b_c)+2(q_c+r_c)\ge B_0 .
$$
等号必须 $\gamma=2$ 且 $q_c=r_c=0$，此外原线质量 $b=1$。若一开始就有 $B_c/g\ge2$，必有 $L_c\ge B_0+b_c$。

对低重根保留 [G7230](../balanced-disks-20270101/thirdshare107.md) 的 $L_c\ge2B_0/3$，对无穷保留 [G7234](../balanced-disks-20270101/infinitecost107.md) 的 $L_\infty\ge0$。记 $R_+$ 和 $R_-$ 为高、低根的个数。没有 $A_c=B$ 的根，由 [G245](../rulings-20261219/moving18.md)。于是
$$
             2\delta\ge 2+(R_+-2)B_0+2R_-B_0/3 .
$$

## G7256b　有限分歧和的形式

以 [G7059](../paired-branches-20270101/jumpindex105.md) 的全局轨道和记为 $J_{\rm tot}$，与本卷分裂段的 $J$ 区分。由 [G7172](../balanced-disks-20270101/normalizeddefect107.md) 对 $\delta$ 的定义，
$$
          H\ge J_{\rm tot}+G_*+
                          \big(R_+-2+2R_-/3\big)B .
$$
因此有两个高重根时已可排除 $\delta=0$。若恰有两个高重根且 $\delta=1$，不能再有低重根，两个方向都须满足上节的等号。该条件还没有排除两个高重根。
