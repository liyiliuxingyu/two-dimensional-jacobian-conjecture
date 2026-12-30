# 再比较最高两项

## G4361a　模三后的唯一剩余点

沿 G4360 留下的情况，$C=3/2$。若 $M\equiv1\bmod3$，则 $C+M-1\equiv0$，故 $G\equiv(uZ)^M$，$T$ 常数项为一，仍互素。若 $M\equiv2\bmod3$，则 $C+M-2\equiv0$，$C+M-1\equiv1$。因此
$$
             G\equiv (uZ)^{M-1}(uZ-1),\qquad
                   T\equiv 1+(u'/3)Z\pmod3 .
$$
只有 $u'/3\equiv-u\bmod3$ 时才可能有共同根。这里的除法先在有理数中做，再取模。

## G4361b　转为层指标的条件

由 $q=3^s q_0,\ 3\nmid q_0$ 及 $\epsilon=1$，得
$$
                  q_0u=q+h/2,\qquad q_0u'=h/2+i .
$$
上面的同余等价于 $h/2+i\equiv-3(q+h/2)\bmod9$，即 $i\equiv-2h\bmod9$。合并可知，若有共同根且 $\gcd(q,p-i)>1$，则必须
$$
   \gcd(q,p-i)=3,\qquad
    \epsilon=1,\quad M\equiv2\bmod3,\quad i\equiv-2h\bmod9 .
$$
确实当 $3^2\mid q$ 时，$q_0u'=qM-p+i$ 的三进阶为一，迫使 $p-i$ 的三进阶也为一。若 $q$ 只含一个因子三，公因数的三进阶自然为一。

这些条件只表示模三检验未能排除，不能推出特征零的共同根。$q\mid p-i$ 的整指数情形依然按 G4351 的约定另行处理。
