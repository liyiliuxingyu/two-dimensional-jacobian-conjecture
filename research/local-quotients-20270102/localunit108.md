# 将全局质量单位改成一个底值的单位

## G7248a　两个容易混淆的最大公因数

取 [G247](../rulings-20261219/rectangle18.md) 的普通矩形。记两目标为 $F,G$，乘子 $u>v>1$ 互素，$S=u+v$，纵次 $uB,vB$，$[y^{uB}]F=a(x)^u$。固定 $a$ 的高重根 $c$，零阶 $A_c>B$。按 [G7221](../balanced-disks-20270101/fibergcd107.md) 记 $B_0=B/g_0$，
$$
    g_c=\gcd(B_0,A_c/g_0),\qquad
    b_c=\gcd\big(g_c,\{N_O/l_O:O\mid c\}\big).
$$
令
$$
    g=g_0 b_c,\quad n=B/g,\quad \alpha=A_c/g,\quad
       b=B_c/g,\quad \gamma=\gcd(n,\alpha)=g_c/b_c .
$$
这里 $B_c$ 是原线的质量，$b$ 是正整数，因为原线本身列入公因数。以下小写 $g$ 一律是这一个有限底值的单位。

## G7248b　逐组归一

正末组记归一质量 $N=m_O/g$、归一分子 $Z=z_O/g$。原零组记 $N=m_O/g$。这些量都是整数，理由是 [G7169](../balanced-disks-20270101/shrinkperiod107.md) 给原正组的 $N_O/l_O=\gcd(m_O/g_0,z_O/g_0)$，原零组为 $m_O/(s_Og_0)$。保留原中心、尺度、轨道分母和截断。

因此 [G7228](../balanced-disks-20270101/firstcluster107.md) 与 [G7229](../balanced-disks-20270101/heavier107.md) 的质量论证逐字适用，得到 $n\ge2b+1$。但纵首系数在其他底值的阶未必被 $g$ 整除。不能在全局自动写出 $a(x)^{1/g}$。本卷仅在固定底值以 $w=(x-c)^{-1}$ 对原多项式作展开。
