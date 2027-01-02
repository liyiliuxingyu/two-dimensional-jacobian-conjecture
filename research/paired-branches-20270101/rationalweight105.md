# 允许有理数高度的全局空间

## G7052a　不再预设多项式的次数

给非负有理数 $t$，令
$$
     \mathcal V_t=\{P\in\mathbb C(x)[y]\mid
                       \nu_i(P)\le tE_i\text{ 对全部底值和组成立}\}.
$$
与 G7032 的整数定义相容。事实上，有限原线组使它的元素都是多项式。令 $t=k/N$，$k\ge0,N>0$ 为整数。对 $P^N$ 用 G7051，得到
$$
    \deg_y P\le tB,\qquad
     \deg_y P=tB\ \Longrightarrow\
             ([y^{tB}]P)^N=\text{非零常数}\cdot a^k .
$$
特别 $t=0$ 时只有常数，纯底函数在所有底值都无极点。这里一般按非零多项式读次数结论。

## G7052b　对另一次数的限制

在无穷底值，各组高度全为零。设 $\deg_y P=D$，取各组 $M m_i$ 个自由点，$MB>D$。按 G7048 的弱结论选 $D+1$ 点，插值得
$$
               \operatorname{ord}_\infty [y^D]P\ge-D A/B,
                     \qquad A=\deg a .
$$
这是纵首系数的次数界。要对所有系数得到界，可以用 G7033 的分式基在无穷处直接计算，或固定一组足够多的自由点作插值。因此 $\mathcal V_t$ 有限维。上述首系数界本身未单独控制所有低次系数。

因为圆盘极阶在乘法下相加，有 $\mathcal V_t\mathcal V_z\subseteq\mathcal V_{t+z}$，而 $F\in\mathcal V_u,\ G\in\mathcal V_v$。两个目标的正组都达到各自上界。
