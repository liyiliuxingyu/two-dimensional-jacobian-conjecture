# 一个有理函数的次数正好是交数

## G5442a　消掉二次扩张

取
$$
       L=Y^2-(\partial Y)^2
        =Y^2-\frac4{m^2}(X^2-4)\frac{B^2}{A^2},
        \qquad A=X'/g,\quad B=Y'/g .
$$
这里 $A,B$ 是互素多项式。第一因子 $Y+\partial Y\sim 2u^{md}$，第二因子 $Y-\partial Y=E-\partial E$ 在 $\ell-md$ 次的系数为
$$
                -\tfrac12\operatorname{lc}(H)
                                 \left(2-\frac{\ell}{md}\right).
$$
严格上界 $\ell<2md$ 确保非零。所以 $L$ 的无穷极阶恰为 $\ell$。不必讨论微分方程全部代数解的形式。

## G5442b　约分以后再微分

逐项求导并用 $X'=gA,\ Y'=gB$，得到
$$
 \begin{aligned}
      L'&=2B\,J/A^3,\\
      J&=gYA^3-\frac4{m^2}
                \big(XgA^2 B+(X^2-4)(A B'-B A')\big).
 \end{aligned}
$$
$J$ 为非零多项式，因为 $L$ 有正极阶。由 $\deg A=2d-1-K,\ \deg B=md-1-K$ 比较无穷次数，得到
$$
            \boxed{\deg J=\ell+(6-m)d-3-2K .}
$$
因此 $\ell\ge(m-6)d+3+2K$。这一步先约掉公因子才求导。若从未约分的两个导数直接估次数，就少用 $2K$。
