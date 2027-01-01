# 纵次只能是约去后纵次的整数倍

## G7177a　剩余变量的最小周期

在一个中心的域内以 $y-b_i$ 展开 $T$。$j$ 次系数指数属于 $r^{-1}\mathbb Z$，故要在尺度 $\theta_i$ 上给指数零，须 $rj\theta_i\in\mathbb Z$，即 $l\mid j$。G7176 给出最高剩余次数，故
$$
            \frac d{B_0}\frac{N_i}{l_i}\in\mathbb Z .
$$
同理，由 $c_d$ 的除子可知 $(d/B_0)\operatorname{ord}_c a_0$ 在所有底值为整数。再加 $(d/B_0)B_0=d$ 也为整数。

G7169 指出 $N_i/l_i$ 在原正组为 $g_O/g_0$，在原零组为 $m_O/(s_Og_0)$。本节这些乘数合起来正是 [G7060](../paired-branches-20270101/sharpergcd105.md) 定义 $g_0$ 用的全部数各除以 $g_0$，故最大公因数为一。只须有限个数就有此性质。

## G7177b　首项滤过每次至多加一

于是 $d=kB_0$，$k$ 是非负整数，且
$$
                     [y^{kB_0}]T\in\mathbb C^*a_0^k .
$$
令 $\mathcal U_0=\mathbb C$。对任何 $k\ge1$，$\mathcal U_k^-=\mathcal U_{k-1}$，相邻维数差只有零或一，$\dim\mathcal U_k\le k+1$。若有 $P\in\mathcal U_1$ 非常数，则 $1,P,\ldots,P^k$ 因纵次不同线性无关，已是整个空间的基。

这一步尚不排除第一层只有常数、某个高层却出现非常数的情形。为此要同时控制原平面以外的所有极点。
