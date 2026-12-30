# 一次支撑的对数坐标

## G4289a　不用反函数的一阶导数

复核 [G4277](../axis-contact-20261230/cubicslope70.md)。置 $a=u+g(x)$，另一因子 $f=a^3+B(x)a^2+C(x)a+c$，$c\ne0$。$\partial_x$ 在 $(x,a)$ 中取。若 $f_x=0$，则 $f$ 为关于 $a$ 的可分解三次多项式。故
$$
   d\log a\wedge d\log f=-\frac{f_x}{af}\eta
$$
非零。对合对此式左侧乘 $\det M$，右侧变为 $-f_x(z,a^\iota)\mathcal J\eta/(a^\iota f^\iota)$。所以前卷的导数比顺序及符号正确。这里在函数域计算，允许两边在临界曲线上同时消失。

## G4289b　先在分母处分开次数

若 $\rho(a)=-t<0$，由 [G4039](../conjugate-axis-20261230/smallroot67.md) 第一个非常数系数，$0<t\le r-G_0-1<r$。$z,a^\iota,f^\iota$ 对 $u$ 的首系数都是常数。把 $f_x(z,a^\iota)$ 的两个非零项作比，其次数差为
$$
                         (\deg B-\deg C)r-t\ne0 .
$$
其中一项为零时直接取另一项。因而 $f_x(z,a^\iota)$ 的首系数为常数。其余各因子的首系数也恒定，所以 $f_x(x,a)$ 的首系数恒定。$B$ 非常数时得到 $\deg B=1$，否则得到 $\deg C=1$。这里并没有把两个变量分开取偏导后再随意交换求导顺序。
