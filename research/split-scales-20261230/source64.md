# 在哪里使用三片这个假设

## G3728a　本卷要复核的步骤

沿用[G3648](../intermediate-orbits-20261229/outside63.md)的复平面 Keller 扩张。目标域为 $F=\mathbb C(U,V)$，中间域为 $F\subsetneq M_{\rm fld}\subseteq\mathbb C(x,y)$，次数为 $n$。令 $a=U^q/V^p,b=V^\alpha/U^\beta$，其中 $p>q>1$ 互素，$q\alpha-p\beta=1$。固定充分大的 $|b|$，方向 $a$ 在非固有值首方向 $\gamma$ 的小闭盘内移动。假定盘内群一共移动三片。

[G3666](../intermediate-orbits-20261229/smallthree63.md)给出一个盘外轨道，底圈平凡，盘边为三轮换。[G3702](../intermediate-orbits-20261229/notriples63.md)再给出全部真像的经线都是换位。设 $Z$ 为中间正规化，$T_i$ 为其全部真分歧轴。按[G3713](../intermediate-orbits-20261229/affineruling63.md)至[G3715](../intermediate-orbits-20261229/rationaltree63.md)，在 $X=Z\setminus\bigcup_i T_i$ 上有满的仿射直线纤维化 $t:X\to\mathbb A^1$ 及有理坐标 $v$，使
$$
       M_{\rm fld}=\mathbb C(t,v),\quad U,V\in\mathbb C(t)[v],
                        \quad dU\wedge dV=dt\wedge dv .
$$
后面会逐项标出只需更弱假设的地方。

## G3728b　两种局部计数

本卷先完成[G3727](../intermediate-orbits-20261229/continued63.md)提出的分裂问题。将[G3012](../local-fibres-20261227/nodecurve56.md)的缩放直接置于中间域，在单个连通部分上取系数，不先把所有部分的前缀拼起来。另在终式上用全体有限单根计算必须留出的片数。两个计数都在同一大 $U$ 上做。

所用的初始纤维化及正方向终止仍是旧卷手证输入。本文会直接检查开根的等价关系、首面逆解和正方向各阶段的严格次序。没有从这些局部数据预设一般猜想获证。
