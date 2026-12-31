# 保留双重原点的底坐标

## G6528a　要加强的分类

在复数域取矩形型 Keller 反例 $dU\wedge dV=dx\wedge dy$，函数域 $K=\mathbb C(U,V)\subseteq F\subseteq L=\mathbb C(x,y)$。用 $x$ 在 $F$ 上的最小多项式定义系数曲面 $T_F$ 和纵次数 $r_F$。下文讨论 $r_F=2$，具体定义见 [G6377](../companion-contacts-20261231/coefficientimage97.md)、[G6386](../companion-contacts-20261231/selfdegree97.md)。$R$ 是 [G245](../rulings-20261219/moving18.md) 对纵变量 $y$ 定义的辅助多项式。

[G6496](../conjugate-intersections-20261231/lineargraph98.md) 留下二次曲线和直线、二重分母根、多项式三次三种分支。分别检验前两种能否强迫 $R$ 一次。关键是从两种分支各自得到同一张曲面
$$
                     S_2=\{Z^2=1-z^2u\}.
$$
它向 $z$ 轴的投影在零处有两个不交分量，其余纤维为仿射直线。要在原域中控制 $z$ 的极点，先要保证矩形化不会换掉这个坐标。

## G6528b　先放宽极阶

先对 [G6518](../conjugate-intersections-20261231/ringcondition98.md) 的整个族取
$$
       h=H(z)/z^a,\quad H(0)\ne0,\quad a\ge2,\quad\deg H\le a-2,
       \qquad A_h=\mathbb C[z,v]\cap\mathbb C[z,v-h] .
$$
假设其中有 $P,Q$ 满足 $dP\wedge dQ=J\,dv\wedge dz$，$J\ne0$ 为常数。此处不预设 $P,Q$ 的支撑。$S_2$ 对应 $a=2,H=1$，后面将把它上的正则函数写到此环中。
