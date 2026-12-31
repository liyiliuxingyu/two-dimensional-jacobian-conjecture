# 两种基本群的满射及其核

## G6477a　先去掉若干竖直像

对 $r_I>0$，另记 $\beta_I=|\pi_1(T_I^o)|$。由 G6468 开浸入有满射
$$
                \mathbb Z/\beta_I\longrightarrow\mathbb Z/b_I.
$$
因为环路可小扰动避开补集，故 $b_I\mid\beta_I$。核由补集中各条曲线在一般点的小环路生成。确实，对在较大开集中可缩的环路，取填充盘并固定边界作一般位置扰动，避开补曲线的奇点和交点，与其光滑部分横截。挖掉有限个小盘，余盘关系即写出这些环路及其共轭的乘积。群循环，故不必再取共轭。

## G6477b　每个小环都来自原平面

按 [G6383](../companion-contacts-20261231/openinclusion97.md)，$W_I^\circ\setminus T_I^o$ 中每条曲线都有仿射提升且全是竖直线，这些直线只可能在 $P_0$ 的根处。取任一这样的提升，在一般点原平面到 $W_I^\circ$ 局部同构，横截小环落在 G6468 的柱面中，给出上段所需生成元。

又柱面中所有环路都在原平面可缩。因此
$$
 \operatorname{im}\big(\pi_1(B^\circ\times\mathbb A^1)
                        \longrightarrow\pi_1(T_I^o)\big)
              =\ker\big(\pi_1(T_I^o)\to\pi_1(W_I^\circ)\big).
$$
在左侧可以直接用各个有限坏底值的绕行来计算。
