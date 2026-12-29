# 四个阶方向的排列

## G3542a　先定两个目标单项式的形状

沿用 G3541，先设 $b\ne d$。在临界参数上有
$$
    X=(t-1)^{d-1}\big((d/b-1)t+1\big),\quad
    Z=-(d/b)t^{1-b}(t-1)^{d-1}.
$$
用 $\mathbf u,\mathbf v$ 表示 G3519 中的两个逆矩阵列。括号的一次根、零、一、无穷处依次给出
$$
        \mathbf u,\quad -(b-1)\mathbf v,\quad
        (d-1)(\mathbf u+\mathbf v),\quad
        -d\mathbf u+(b-d)\mathbf v .
$$
$\rho\ne0$ 迫使 $-\mathbf v$ 非负。若 $\mathbf u$ 有负坐标，它就严格负，而 $\mathbf u+\mathbf v$ 也严格负。这两方向不共线，矛盾。因此 $\mathbf u$ 非负。必要时交换 $P,Q$ 使行列式为负，即 $BC-AD<0$，就有
$$
   X=cP^A Q^{-B},\quad Z=c'P^C Q^{-D},\qquad
   A,D>0,\quad B,C\ge0,\quad AD>BC .
$$
此时 $\mathbf u=(D,C)/(AD-BC)$，$-\mathbf v=(B,A)/(AD-BC)$。

## G3542b　按 $\rho$ 的符号

若 $\rho>0$，只有最后一个方向能有负坐标，故 $C\ge A,\ D\ge B$，又 $AD>BC$ 给 $D>B$。同时 $\tau=(d-b)\rho/d$。

若 $\rho<0$，只有第三个方向能有负坐标，故 $C<A,\ D<B,\ \tau=\rho$。最后一个方向非负给 $b<d$ 及
$$
                  dD\le(d-b)B,\qquad dC\le(d-b)A .
$$
两次都用到至少一个方向出现负坐标，因某一个目标坐标的正幂为非常数有理函数。
