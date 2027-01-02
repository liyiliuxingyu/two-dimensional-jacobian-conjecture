# 短边十二的一项条件排除

## G7606a　从两次修正返回几何

沿 [G7448](../mixed-primitives-20270102/singlechart110.md) 的一高一低假设，取 $k=4,a_0=0$。于是普通矩形中 $B=12,A=36$，两个目标的次数因子为 $(u,v)=(4,3)$。这里 $A,B$ 是矩形指数。由 [G7456](../mixed-primitives-20270102/qshape110.md)、[G7458](../mixed-primitives-20270102/qtop110.md)、[G7472](../mixed-primitives-20270102/targetpoly110.md)、[G7475](../mixed-primitives-20270102/thirdedge110.md)，第二张图中 $z$ 次为四和三，$q$ 次为十二和九，第三张图整性成立。取 $c=1$ 后两个最高 $q$ 系数为 $(1-z)^4,(1-z)^3$。

在 $p=Xs^4$ 中行列式为 $-C z^6p$，$p=0$ 时两个目标均无正的 $z$ 次，因 [G7449](../mixed-primitives-20270102/xyregular110.md) 给 $\mathbb C[X,s]$ 整性。最高两式在 $p=0$ 都有单零。由 [G7566](../quadratic-edge-20270102/conditionalgeneral111.md) 必有 $\det M_6(g)=0$。但 [G7586](checkprime112.md) 的接触阶与 [G7605](singlefour112.md) 给矛盾。

## G7606b　精确范围

因此上述一高一低且参数为零的配置不可能。前卷 [G7437](../mixed-primitives-20270102/mixedresult110.md) 从混合根集到一高一低的归约只在短边九建立。本章没有把那条归约自动移到短边十二，特别没有排除多个低重根、多个高重根或高重根未取等的可能。

这里也未排除同一短边的 $(u,v)=(4+11a_0,3+8a_0)$ 且 $a_0>0$ 的情形。几何输入与两次修正的手写论证仍应独立复核。
