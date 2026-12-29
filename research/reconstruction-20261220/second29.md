# 在第二个直线纤维化上计数

## G594a　选取投影

记 $X^\circ=\mathcal Z\setminus\bigcup_i D_i$。由 [G241a](../rulings-20261219/ruling18.md) 取 $t:X^\circ\to\mathbb A^1$ 一般纤维为仿射直线。按 [G243](../rulings-20261219/hamilton18.md) 记一般纤维坐标 $y$ 使 $\omega=dt\wedge dy$，因而
$$
            D_t=\{t,-\}=\partial_y
$$
在 $\mathcal O(X^\circ)$ 上局部幂零。取 $n=\deg_y U$，$p_n(t)=[y^n]U$，$d=\deg p_n$。本章选择满足 $d\ge n$ 的投影。

若 $X^\circ$ 非平面，G243a 自动给出该条件。若为平面，则按 [G552a](../vertical-20261220/degree28.md) 取矩形归约的长边坐标作 $t$。此处只用到边界上 $U,V$ 的共同次数比及 $X^\circ$ 是平面，无须只有一条真轴。因为映到目标的域次数 $qb>1$，限制到该平面的映射有非空非固有值集，任一分量的两次数比都是 $q:p$，所以同样可保留目标坐标。此时 $d>n$。

按 [G244](../rulings-20261219/axis18.md)，$t$ 延为 $\mathcal Z\to\mathbb P^1$ 的态射，真轴全为竖直。每根纤维的约化分量是两两不交的仿射直线。记
$$
 I_\infty=\{i:t(D_i)=\infty\},\qquad
              R_i=-\operatorname{ord}_{D_i} t\quad(i\in I_\infty).
$$
这组非空。由 (244b)，$n=\sum_{I_\infty}R_i \deg(U|_{D_i})$，故置
$$
                  B=\sum_{I_\infty}R_i K_i,\qquad n=q B .
                                                               \tag{594}
$$
本章 $B$ 为正整数，不是前面构造中的多项式。

## G594b　$Y$ 无穷只给一个有限底值

在一般 $w$ 上的 $Y=\infty$ 处，$U$ 的极阶为二，$\omega$ 的极阶为 $mr+3$。用 G243c，若 $t$ 有极点或非常值剩余，则 $2\ge n(mr+2)$，矛盾。因此存在有限常数 $\gamma$，使
$$
                 t-\gamma=T(w)Y^{-R}+\cdots,\qquad R>0 .
                                                               \tag{594a}
$$
这里是关于 $Y^{-1}$ 的展开。对固定一般 $w$，有理函数 $Y\mapsto t$ 的极点只在 $I_\infty$ 对应的有限轴点，故度数为 $B$。于是
$$
           [F:\mathbb C(w,t)]=\deg_y w=B,\qquad R\le B .
$$
此外 $T(w)$ 是 Laurent 多项式。在 $w\ne0$ 上每条 $D_i$ 有 $w$ 上的首一方程，因为 $w|_{D_i}$ 有限，坐标 $Y$ 在该开集正则。将对应于各极轴的首一方程按 $R_i$ 乘回 $t-\gamma$，得到无极点的正则函数，属于 $\mathbb C[w,w^{-1},Y]$。再取最高 $Y$ 项即得结论。
