# 二次投影的非线性底参数

## G5998a　在一元商环中作长除法

回到 G5994，设 $e>1$，故 $e\ge3,\ r=d/e\ge3$ 均为奇数。取 $Q$ 首一且无次首项，在
$$
                 \mathcal A=\mathbb C[t,x]/(Q(x)-S(t))
$$
中记 $U=Q',\ W=xU-mS,\ H=t-\alpha$。$Q(R)-S=HD^2$，故 $Q(R)-S$ 整除 $H((Q(R)-S)')^2$。先模掉 $x-R$ 检验分子，得到
$$
             J=H\frac{(R'U-S')^2}{R-x}\in\mathcal A .
$$
基为 $1,x,\ldots,x^{m-1}$。$W=xQ'-mQ$ 的次数至多 $m-2$，允许恒定和零。定义
$$
       y=\frac{SR'}{RS'},\qquad
       T=\frac{(1-my-yW/S)^2}{1-x/R}.
$$

## G5998b　五维上界

在独立变量 $s=Q(x)$ 的同一基上，写
$$
                  U^2=A_0+sA_1,\qquad xU^2=B_0+s B_1 .
$$
仍令 $E=\langle U,A_0,A_1,B_0,B_1\rangle$。用平方恒等式
$$
     J=H\left(\frac{R'^2}{R}U^2+\frac{R'^2}{R^2}xU^2
                   -2\frac{R'S'}R U+\frac{S'^2}{R}T\right).
$$
作用任一消去 $E$ 的常行 $L$。因 $T$ 的坐标有界，$\deg(H S'^2/R)=2e-1-d<0$，故 $L(J)=0$。又 $H S'^2/R$ 非零，所以 $L(T)=0$。这里对线性底时也有恒等式，后面对非整倍数余项的使用才要求 $e>1$。
