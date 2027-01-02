# 整闭性给出第二个收尾

## G6745a　不必分类有理原函数

把 G6744 中的积分右端当作 $r$ 的多项式，系数在 $\mathbb C[z]$ 中，首系数为非零常数 $p_j/(aj+1)$。移去左边的 $u$ 并首一化，便得
$$
              r\text{ 对 }\mathbb C[z,u]\text{ 整}.
$$
而 $r\in\mathbb C(T,w)$，$\mathbb C[z,u]\subseteq\mathbb C[T,w]$，后者整闭，故 $r\in\mathbb C[T,w]$。特别
$$
         A=z+r^a\in\mathbb C[T,w]\cap\mathbb C(T)=\mathbb C[T] .
$$
不能在这里直接使用 $\mathbb C[z,u]$ 的整闭性，因尚未知道 $r$ 属于该环的分式域。

## G6745b　多项式之积为一

此时 G6744 的 $\lambda,A',\sum p_iA^i$ 均为多项式，且乘积为一。三者都是非零常数。因此 $A$ 一次，$j=0$，$u=p_0r$。$r=\lambda(w-\beta)$ 正则且 $\lambda$ 非零常数，故 $\beta$ 是多项式，显式逆如 G6741。

这条证明只用形式多项式运算、一元有理函数导数的常数域和多项式环的整闭性。特别不需要二次情形的无穷处分析，也未使用关于一般 Keller 映射的分类结论。
