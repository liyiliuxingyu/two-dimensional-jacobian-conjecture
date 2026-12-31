# 留下第一部分的非零负幂

## G5559a　第二部分的精度不可替换

若 $z-m\le d\le2z$，则 $d\ne0,\ d<s$。第二部分有非零首系数，对应次数满足
$$
                       -4(m+z)-2\le4d-8z-2<0 .
$$
按 [G5278](../branch-moments-20261231/boundedterms83.md)，$T^s$ 在该部分的次数至多 $4(s-\theta)-8z-2$，严格低于左端，因 $\theta>j+m$。余项偶部也严格低于左端。再次矛盾。由此去掉常数后只可能 $Q=0$ 或 $d<z-m$。

## G5559b　读出 $c_*$

现在 $Q$ 的第一部分次数至多 $4(d-z)-1<-4m-1$，而 $T^s$ 的第一部分如 [G5289](../branch-moments-20261231/squareend83.md) 为
$$
               \pm\frac{2\sqrt{A(w_0)}}{\nu b}
                             +O(b^{4(j-\theta)-1}),\quad \nu=-\Delta\beta .
$$
误差同样足够小。由 G5557，若 $c_*\ne0$，则 $L_1(w_0)$ 有非零负次项。这违反多项式性，故 $c_*=0$。

[EarlyTail.lean](EarlyTail.lean) 核对乘积恒等式、非零多项式的次数矛盾及本节与后文的整数比较，见[依赖输出](earlytaillean.log)。从真实方程导出 $E$ 的次数及 Laurent 投影的首项计算仍为手写。
