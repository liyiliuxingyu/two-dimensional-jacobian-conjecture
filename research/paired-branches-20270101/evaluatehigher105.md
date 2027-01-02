# 把评价界转为分歧约束

## G7065a　整数高度的直接形式

取整数 $1\le K\le u$，有 $W_K=\mathcal L_K$。定义 $A_K$ 为满足 G7064 的条件时 $\sum_{\mathcal A}b_O$ 的最小值。该值存在，因为可以取足够多个普通原线。必有
$$
                   \chi_K\le\dim\mathcal L_K\le K A_K .
$$
代 G7043 得
$$
                H\ge(K+S)L+\frac1K\sum_O T_O(K)-2A_K .
$$
右侧更换目标顺序后仍有效，允许选择两个不同的 $K$。

## G7065b　非整数高度扣去不可用的低项

令 $0<t\le1$。从 $\mathcal V_0$ 起到高度 $t$，包含全部严格更低权的空间都在 $W_t$ 内。当 $\epsilon(t)=1$ 时，$W_t$ 正好去掉该权的一条最高次直线，否则无须去项。故若 $C_O[t]$ 仍按 G7057b 的有理权定义，且 $\mathcal A$ 满足 G7064，则
$$
    \Delta\ \ge\
      1+\lceil g_0 t\rceil-1+\sum_O C_O[t]
                   -\sum_{\mathcal A}\lceil t b_O\rceil .
$$
因为首个一来自常数，正权严格低于 $t$ 的许可最高项共有 $\lceil g_0t\rceil-1$ 个，未实现的低项和最高项合计至多 $c_1+d_1\le\Delta$。对各个 $t$ 可以取最大值，不能将这些重叠的下界相加。
