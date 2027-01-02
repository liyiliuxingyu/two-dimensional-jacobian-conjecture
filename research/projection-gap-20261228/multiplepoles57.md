# 极点乘积强化次数估计

## G3164a　不保留重复的极点因子

将 G3162 与 G3163 中的导数重数代入 (3161b) 并在唯一分解域内比较。所有射影极点因子只可能有 $Q$ 的不可约因子，故
$$
            Q^D\gamma\prod_{\lambda\in\Lambda,\ \lambda\ne\infty}
                                  (U-\lambda V)
                         =C V P_0^H,\qquad C\in\mathbb C^* . \tag{3164}
$$
特别地，无穷射影极点的因子在消去 $T$ 时恰好全部抵消。没有假设不同极点对应的 $Q$ 分量数相同。

设 $s_f$ 是有限射影极点数，$d_0=\max(\deg U,\deg V)$，$w_+=\max(0,\deg w)$。每个有限因子的次数都恰为 $d_0$。否则在总次数赋值处 $w$ 趋于某个有限射影极点，这会使 $h(w)$ 的次数严格为正，而 $Y-Xw$ 的次数至多为零，矛盾。又 $\deg V=d_0-w_+$。因此
$$
     -\deg\gamma=cDM-H\deg P_0 +(s_f-1)d_0+w_+ .             \tag{3164a}
$$
因为 $s\ge2$，至少有一个有限射影极点。

## G3164b　雅可比的严格上界

如 G3122b，
$$
 -(D+c+N)M=\deg[X,Y]=\deg(\gamma[\gamma,w])
                      \le2\deg\gamma+\deg w-2 .
$$
结合 (3164a)，得到必要不等式
$$
        2(cD-H D)<D+c+N .                                   \tag{3164b}
$$
这里用到 $H\ge0,\ \deg P_0\le DM$ 以及 $2w_+\ge\deg w$，严格号来自两次求导。
