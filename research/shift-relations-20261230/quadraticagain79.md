# 回到一般二次坐标

## G4956a　与项数无关的另一问题

从这里起不再假定任何稀疏性。回到 [G4786](../adjacent-coefficients-20261230/quadratics77.md) 至 [G4791](../adjacent-coefficients-20261230/evenrow77.md) 的二次坐标，在特征零代数闭域 $K$ 上写
$$
 \begin{gathered}
   V=A(w)X^2-2D(w)X+G(w),\\
   U=h(w)X^3+r(w)X^2+k(w)X+l(w),\\
   V_w U_X-V_X U_w=\mathcal J=wX^4-4X^2+16c,\qquad c\ne0 .
 \end{gathered}
$$
这里 $X=2S$，$r$ 是 [G4787](../adjacent-coefficients-20261230/Wronskian77.md) 的 $j_2$。系数均为多项式。要求两坐标都在 [G4782](../adjacent-coefficients-20261230/generator77.md) 的交环内。这一形式由一个交环内的二次坐标及其常非零行列式搭档，经降次、缩放得到。

## G4956b　新的次数约束

只研究 $\deg A=2j,\ \deg h=3j,\ j\ge1$ 的分支，置 $B=D/A,\ z=\partial B$，其中 $\partial$ 表示有理函数在无穷的分子次数减分母次数。本组将推出
$$
     j\text{ 是偶数},\qquad z\ge1,\qquad
                   j\le4z,\qquad 9j\le28z+18.
$$
因此 $\deg A$ 若超过一，必为四的倍数。这包括对 $\deg A=6$ 的另一条排除证明，不用前卷的有限矩阵。还没有排除 $\deg A=4$。

方法是把两个 $X$ 偏导的公共零点连同重数搬到 $\mathcal J=0$，再在这条曲线上选择一个无穷次数小的多项式。
