# 任意单项主部的反向平面映射

## G6583a　选一个简单原像

在 G6580 取 $m\ge2$，任取 $C_m$ 的根 $\tau$。由 $C_m(0)\ne0,\ C_m(1)=1$ 知 $\tau\ne0,1$。取 $b_0^2=1-\tau$，则 $B_m(b_0)=\pm1$，两种符号可由 $b_0$ 变号互换。$B_m'(b_0)\ne0$。

取独立变量 $X,Y$，置
$$
 \begin{aligned}
   b&=b_0+X^mY,\qquad T=1-b^2,\\
   z&=XT,\qquad Z=B_m(b),\qquad u=C_m(T)/X^m .
 \end{aligned}
$$
因为 $T-\tau=-X^mY(2b_0+X^mY)$，$u$ 在 $X=0$ 处也为多项式。三者满足 $Z^2=1-z^m u$。在 $X=0$ 沿 $u=-2b_0 C'_m(\tau)Y$ 一次扫过一条特殊线。

## G6583b　面积和域次数

由 G6575，
$$
            \frac{dZ\wedge dz}{z^m}
                     =\frac{k_m}{X^m}\,db\wedge dX
                     =-k_m\,dX\wedge dY .
$$
故整张平面无分歧。G6580、G6581 取 $a=c=1$ 即得域次数 $2m-1$。这类映射属于 Adachi 的[命题 3.3](https://hexagonmath.org/pdf/2612.02925v2#page=6)及其平面限制的构造。这里从异号插值的必要条件反向导出同一族，并用显式系数研究中间域。
