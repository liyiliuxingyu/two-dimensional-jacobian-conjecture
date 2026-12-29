# 不论有无旋转都还可缩短范围

## G3412a　两个互逆截断的乘积

在 G3404 的全部条件下，$n\ge2$。若 $e=n$，G3408a 的首方程给 $A=1$，于是 $N=1+c u^n,\ c\ne0$。这时取 $k=n$，由 G3411b 得 $R\ge n+2$，违反 $2R-1=n$。所以 $e>n$，$A$ 非常数。

利用 [G3152](../projection-gap-20261228/companiongap57.md)，有
$$
              AT=1+u^e S,\qquad
             0\le\deg S\le e-n-a .
$$
确实 $A,T$ 在零处互逆到 $e$ 阶，次数分别为 $e-n$ 及至多 $e-a$，而 $A$ 非常数保证 $S\ne0$。于是总有 $e\ge n+a$。换回 $m$，当 $n=3j+1,r>3$ 时得 $2m\ge 2n+5$，当 $n=3j+2$ 时得 $m\ge n+2$，当 $r=1$ 时得 $m\ge n+1$。

## G3412b　商点给出的独立限制

对 $r=1$，[G3279](../contracted-lines-20261229/cusppair58.md) 给出的商点次数下界为 $R^2$，由 [G3139](../projection-gap-20261228/finitecompletion57.md) 的总次数得
$$
         (m+n)^2\le3m(m-2).
$$
若 $m=n+1$，则左边为 $(2m-1)^2$，差为 $(m+1)^2$，不可能。由于 $m+n$ 被三整除且 $n\equiv1\bmod3$，此时 $m\ge n+4$。此节关于 $r>3$ 的界弱于 [G3131](../projection-gap-20261228/pointsemigroup57.md) 的单点半群界。其用途是用同一个输入覆盖小差值。
