# 降次点只剩两种权差

## G3243a　最低权系数不能在此消失

若 $A$ 在 $\theta$ 的重数为 $k>0$，则 $B,C$ 均为单位，$k\le r_*$。由 (3242a)、(3241) 及 $p+q\le c_*+zd$，
$$
            (z+2r_*-4)d+c_*+x+2\le(k-2)\tau .
$$
当 $r_*\ge2$ 时不可能，因为左端严格大于 $(2r_*-4)d$。当 $r_*=1$ 时有 $k=1$，不等式迫使 $z\le1$。而 G3242a 已给 $K\ge p+q$，与 (3242a) 矛盾。因此 $A(0,1)\ne0$。

## G3243b　高权式同时消失的情形

令 $i$ 是 $B,C$ 在 $\theta$ 的共同重数，允许 $i=0$。取唯一的常数 $\lambda\ne0$ 使 $\widetilde B=B-\lambda C$ 的重数 $j>i$。记 $\widetilde Y=Y+\lambda X$。若 $i>0$，比较
$$
                 A+X\widetilde B+\widetilde Y C=0
$$
三项的次数 $0,x-j\tau,\deg\widetilde Y-i\tau$。若只有两项达到最大值，作参数方向的导数并乘 $w$，这两项的首部分别乘以对应的不同重数 $0,j,i$ 中的两个，故最高次不再消失。于是 $\deg(wJ)\ge0$。但 $K\ge0$ 由 G3241–3242 得到，$\deg(wJ)=-K-\tau<0$。所以三项同次，
$$
           x=j\tau,\qquad
           2K+(j-i+2)\tau+2\le p+q .                         \tag{3243}
$$
后式由 $\operatorname{ord}_0 W(B,C)=i+j-1$ 代入 (3242)。
