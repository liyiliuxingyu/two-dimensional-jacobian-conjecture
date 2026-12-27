# 写出第二层的相容式

## G2379a　第一层的两个未知数

置 $c_0=C(0),\ d_0=D(0)$，故 $q c_0-pd_0=1$。按 $\nu/w$ 展开 $z=x+Z_1\nu/w+Z_2(\nu/w)^2+\cdots$。在 G2378b 的曲线上设
$$
 \begin{aligned}
      Z&=\frac{yAB-(qBC-pAD)}{\Delta},\\
      b_*&=\frac{y(d_0 A'B-c_0 B'A)-(A'D-B'C)}{\Delta}.
 \end{aligned}                                                \tag{2379}
$$
在 $(x,c)$ 处，$Z=Z_1,\ b_*=b_0/\nu$。确实这是联立
$$
     A'Z+pAb_*=yAc_0-C,\qquad B'Z+qBb_*=yBd_0-D
$$
所得。右端来自 $\widetilde X(0,s),\widetilde Y(0,s)$，其中 $(w/c)^p/w^p=A(x)$ 及相应的 $B(x)$。

## G2379b　消掉第二次位移

在同一曲线上置
$$
 \begin{aligned}
   E_X={}& A\big(\tbinom p2 b_*^2-(p-1)c_0yb_*+y^2U(0)\big)\\
         &\hspace{9mm} -\tfrac12 A''Z^2-C'Z-U,\\
   E_Y={}& B\big(\tbinom q2 b_*^2-(q-1)d_0yb_*+y^2V(0)\big)\\
         &\hspace{9mm} -\tfrac12 B''Z^2-D'Z-V .
 \end{aligned}
$$
实际标号上 $E_X=A'Z_2,\ E_Y=B'Z_2$。故必要条件为
$$
       \mathcal L(z,y;\lambda)=A'E_Y-B'E_X=0
                                  \quad\text{在 }(x,c)\text{ 处}. \tag{2379a}
$$
乘 $\Delta^2$ 后成为 $K_0$ 上关于 $\lambda$ 至多一次、关于 $z,y$ 次数一致有界的多项式。系数会随 $r$ 变化。下一步检查任一复数 $\lambda$ 是否能使它在某个整分量上恒为零。
