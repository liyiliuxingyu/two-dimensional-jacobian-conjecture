# 只有一个根时仍有不同约束

## G3974a　不能从一根推出一次解

现在只假设 $L$ 有 $\beta$ 一个根。由 [G3965](../volume-form-20261230/invariants66.md)，若 $a\ne0$，则 $\ell\operatorname{ord}_\gamma L\ge(\ell-1-u)n>0$，不可能。因此 $a=0$。令 $d=\deg L/n>1$，不先要求为整数。设 $b=\operatorname{ord}_\beta L$，由 G3972
$$
              P_V=A^n L(T)=c_3\xi^{(m+\ell+1)n-\ell b}.
$$
所以
$$
                  1+\frac m\ell\le d\le1+\frac{m+1}\ell .
$$
若 $d$ 不是整数，[G245](../rulings-20261219/moving18.md) 中 $R$ 必为一次。若 $d$ 是整数，则 $R$ 的齐次差方程容许加上 $(t-\beta)^d$ 的常数倍。此时可能有别的 $R$ 根，即使它们不是 $L$ 的根。

## G3974b　适用条件实际是 R 的次数

G3973 的证明逐步只用了 $\deg R>1$。因此即使 $L$ 只有一个根，只要 G245 中由完整展开给定的 $R$ 次数大于一，仍有
$$
       \ell=1,\qquad d=m+2,\qquad \deg P_V=0,
$$
及唯一的单极真轴结论。不能为了使用这一结论任意改变原展开的 $R$。以下把 $\deg R>1$ 称为非一次情形，余下为一次情形。

两种情况中 $d$ 始终由 $L$ 的次数定义。非一次情形的 $d$ 同时是 $R$ 的次数。
