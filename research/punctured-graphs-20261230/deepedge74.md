# 双重例外中的高位数码

## G4584a　复用的对象和问题

回到 [G4351](../quartic-support-20261230/shiftsetup71.md) 的两列分离问题。允许比几何参数更一般的有理数 $A,A'$，令
$$
 H_M(A,C;X)=\sum_{k=0}^M\binom Mk\frac{(A)_k}{(C)_k} X^k,
 \qquad C=\tfrac12+\epsilon,\quad n=2M+\epsilon ,
$$
$M\ge1,\ \epsilon\in\{0,1\}$，括号取上升阶乘。取素数 $\pi\ge5$，令 $\nu=\operatorname{ord}_\pi,\ \nu(0)=\infty$。沿 [G4450](../digit-edges-20261230/scale73.md) 先设
$$
   \nu(A)=\nu(A')=-s<0,\quad \tau=\pi^s,\qquad
              u=\tau A,\quad v=\tau A',\qquad \nu(u-v)=0 .
$$
记 $F,G$ 为代入 $X=\tau Z$ 后的两个首一化多项式，$B$ 为其首一最大公因式。以下 $B$ 与前文图线坐标无关。

## G4584b　想限制共同因子的哪些边

[G4479](../digit-edges-20261230/smallbound73.md) 在 $2n+1\equiv u+v\equiv0\bmod\pi$ 同时成立时，留下分母含 $\pi$ 的边。考虑 [G4464](../digit-edges-20261230/symbol73.md) 的权 $w$、初式 $I$ 及按最简步长取出的 $\widehat{\ }$。在任一边权 $\sigma$，若 $\deg\widehat B>0$，则 $\widehat F,\widehat G$ 均含 $\widehat B$，且由 [G4465](../digit-edges-20261230/angular73.md) 它们各自无重根。

本节目标是获得不要求前两项非零的深度限制。指标 $i$ 指产生该边的数码位置，从零开始。允许 $M$ 任意大。
