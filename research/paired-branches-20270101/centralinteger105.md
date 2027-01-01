# 首个中心断点的一条整除关系

## G7029a　保留短变量的最高次项

暂时允许任意旋转阶 $e$。在 $H$ 的一个有限极点，令 $s=x-c,\ z=y-\beta$，$\theta=k/p$。首个中心断点的尺度为 $z=s^{-R_0}Y$，$R_0=1+S\theta$。由 [G6779](../rotating-centers-20270101/firstweight102.md) 至 [G6783](../rotating-centers-20270101/highstrict102.md)，断点处两目标首式的次数为 $pj,qj$，归一高度为 $\theta$。因此
$$
    \operatorname{ord}_s [z^{pj}]U=p(jR_0-\theta),\qquad
    \operatorname{ord}_s [z^{qj}]V=q(jR_0-\theta).
$$
这里 $[z^{pj}]U$ 表示平移后多项式的系数，属于有理函数域。二者的阶都是整数。由 $p,q$ 互素即知
$$
         a_0=jR_0-\theta=j+jk+\frac{(qj-1)k}{p}\in\mathbb Z .
$$
推导只取两个最高次系数，同时并列的低项不影响它。

## G7029b　排除中心降到一次

于是 $p\mid(qj-1)k$。回到 G7028，$j=1,\ k=1$ 将给 $p\mid q-1$。然而 $q>1$ 且 $4q-1\le2p$，故 $0<q-1<p$，矛盾。

这一检验不要求首个断点处的两个首式也有共同底。在该处两式的外积已经达到非零面积项，只是它们的次数比仍由正严格段固定。把这一步改为假定首式是公共幂会与 [G6780](../rotating-centers-20270101/firstdegree102.md) 的无公共根结论冲突。
