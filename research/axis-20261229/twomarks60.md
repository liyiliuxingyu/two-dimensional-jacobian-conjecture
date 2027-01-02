# 排除两条标记的剩余情形

## G3402a　与新的三次式矛盾

按 G3398b 和 G3401，令 $x=1/h$，有
$$
                  0<x<t<T=(3x-x^3)/2<1.
$$
将 (3398) 乘以 $x^3$ 后，第一部分为 $6l(1-t^2)(3x-x^3-2t)>0$。余下部分为
$$
       B(x,t)=4t^3-2t+(3-9t^2)x+6t x^2+(t^2-3)x^3 .
$$
固定 $x$。在 $[x,T]$ 上，$\partial_t^2 B=2(12t+x^3-9x)>0$。而
$$
           \partial_t B(x,T)=2(x^2-1)^3<0,\qquad
           B(x,T)=x^3(1-x^2)^3/4>0 .
$$
故 $B(x,t)>0$。两部分相加严格为正，违反 G3398 的必要等式 $\mathcal F_l(h,t)=0$。

## G3402b　结论和范围

在 [G3069](../projection-gap-20261228/setting57.md)、[G3111](../projection-gap-20261228/prefixpair57.md) 的单前缀条件下，不能同时有
$$
                 \boxed{W=3,\qquad n=2,\qquad r=2.}
$$
这里的方框列出的是被排除的组合。证明包括 [G3281](../contracted-lines-20261229/rankdefect58.md) 中三组数值例外，也涵盖有额外秩零点的情况。它不依赖 [G3278](../contracted-lines-20261229/localcone58.md) 的首次权或商点局部次数。原来的局部断言仍可在其各自假设下单独使用。

实际上同一单前缀下 $W=3,n=2$ 已无余例。因为 $rm=3p-1$ 排除 $3\mid r$，且 $m=3R-2\equiv1\bmod3$ 给 $r\equiv2\bmod3$。故其余只有 $r>3$，由 [G3156](../projection-gap-20261228/phasebound57.md) 排除。也可用本卷 G3401 的区间直接代替该处相位比较，再用 [G3153](../projection-gap-20261228/quadraticmark57.md) 的二阶条件。未得到所有候选必有两条标记、单前缀或公共分母三的归约。
