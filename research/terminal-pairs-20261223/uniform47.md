# 一元方程的统一分离定理

## G1862a　只用约分后的总次数

存在绝对常数 $K_0$，使得对任意正整数 $m,l,s$ 满足
$$
       s<m\le2s,\quad D=m+l,\quad
       \gcd(D,30)=1,\quad m\nmid D,\quad
                       D/\gcd(D,m)>K_0 ,
$$
下述参数 $\theta\in\mathbb C$ 只有有限多个。要求有两组次数分别为 $m,l$ 的多项式 $F_\pm,G_\pm$，两组都满足
$$
   F_\pm G_\pm'-\theta F_\pm'G_\pm
         =(m\theta-l)t^{D-1},\quad
            F_\pm(0)=G_\pm(0)=1,\quad
            [t^D](F_\pm G_\pm)=-1 ,
$$
而且
$$
             F_+\ne F_-,\qquad t^{s+1}\mid F_+-F_- .
$$
这就是 G1861b 的逆否命题。常数 $K_0$ 无显式取值，有限的参数集仍可随三个次数改变。

## G1862b　为何保留不整除条件

若 $m\mid D$，则即使 $D/\gcd(D,m)=D/m$ 很大，仍可能有无限多个参数。取与三十互素的 $m\ge7$，令 $D/m$ 遍历大于一且与三十互素的整数，用 [G1840a](../critical-axis-20261223/degeneracy46.md) 的族即可。例如 $m=7,\ s=4,\ D=7^{j+1}$，$j\ge1$，都可用同一个构造。故定理中这个限制有实质作用。
