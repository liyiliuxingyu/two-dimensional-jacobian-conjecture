# 二次投影的分歧曲线不能保留

## G4279a　完成平方与常值分支

按 G4278，若 $\deg C=2$，将 $x$ 平移一个关于 $a$ 的一次式再缩放，得到平面坐标 $a,y$ 和
$$
                              f=a y^2+g(a),\qquad g(0)=c\ne0 .
$$
与 G4278b 一样，沿 $y=0$ 让 $a\to0$，对合像也临界，$a'\to\infty,\ f'$ 有界，所以 $g$ 只能为常数。此式也包括 G4276b 中一次因子与 $w$ 成比例的情形，那里已直接具有常数项。

## G4279b　常值仍不可能

设 $f=ay^2+c$。在单位环面上的临界值集合正是 $f=c$。保持它使 $f'=C_2 f^\delta$，$\delta=\pm1$。写 $a'=C_1 a^A f^B$，由 G4272 得
$$
                     A=-1,\qquad B e_1=-(1+\delta)e_2 .
$$
于是 $\rho(a)=-1+3B<0$。在 G4276b 的特殊情形，$\rho(a)=\rho(w)=r>0$，矛盾。

其余情形 $\rho(f)\ge0$，所以 $\delta=1$，由保持 $f=c$ 得 $f'=f$。由 $da\wedge dy=(f/(2y))\,d\log a\wedge d\log f$，有
$$
           \mathcal J^2=(y/y^\iota)^2=a'/a=C_1 a^{-2} f^B .
$$
这与 $a$ 在 $\mathcal J$ 中的正指数矛盾。
