# 势函数只依赖一个线性式时

## G1258a　从两偏导得到有理性

设 (1254) 中 $W$ 代数依赖于非常数线性式 $l=\alpha Y+\beta S$。则 $\alpha,\beta$ 均非零，否则一个横坐标恒零。取 $\lambda=-\alpha/\beta$，在函数域中对该代数函数求偏导得
$$
                      R=X/\lambda .
$$
由 $X,Y$ 代数独立及 $dX\wedge dY=dR\wedge dS$，得 $\partial_Y S=\lambda$，这里在 $\mathbb C(X,Y)$ 的代数扩张中固定 $X$。故 $S=\lambda Y+\eta$，$\eta$ 代数依赖于 $X$。也可从 $R=X/\lambda$ 和 $F(X,Y)=F(R,S)$ 在局部开集直接积分。比较 $P$ 的纵向次高项，有
$$
 \eta=m(X/\lambda)-\lambda m(X),\qquad
             m(x)=-[y^{b-1}]P/(b A(x)).                      \tag{1258}
$$
所以 $\eta$ 是有理函数且 $d_Z=1$。

## G1258b　单根首系数

当 $A=x^a$，(1258) 使 $\eta$ 为 $1/X$ 的多项式，次数恰为 $n$，因为 $S-\lambda Y=\eta(X)$ 的一般次数就是高度投影次数。特别 $\lambda\ne1$。其常数项为零，因 $[X^a]P=Y^b$；其 $1/X$ 项也为零。比较 $A(X/\lambda)\lambda^b=A(X)$，故 $\lambda^{a-b}=1$。由 [G1244](../critical-20261221/top39.md) 还要 $\lambda^L=1$。

若 $\eta=\sum c_j X^{-j}$，由 (1258) 可知 $c_j\ne0$ 必须有 $\lambda^{j-1}\ne1$。因此任何这样的对应都是有限阶的。事实上在有理坐标 $X,Y-m(X)$ 中是对角伸缩，阶恰为 $\lambda$ 的阶。
