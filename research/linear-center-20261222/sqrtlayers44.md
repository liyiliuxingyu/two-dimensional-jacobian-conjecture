# 平方根的三个系数

## G1607a　两个近似方程

在 $\mathbb C((w^{-1}))$ 中计算。写 $Y_r=[s^r]A Y(V)$，则 $Y_0=Y$，又
$$
 Y_1=\frac F{2Y},\qquad
 Y_2=\frac{E-F^2/(4H)}{2Y},\qquad Y_3=-\frac{Y_1}{Y}Y_2 .
                                                               \tag{1607}
$$
因此三者的次数至多是 $N-1,h-N,h-N-1$。记 $v=v_1$，$\partial=d/dw$。逐项展开得到 $Y_1=a_1Y+vY'$，$Y_i=L_iY$，$i=2,3$，其中
$$
 \begin{aligned}
 L_2 &=\tfrac12v^2\partial^2+(v_2+a_1v)\partial+a_2,\\
 L_3 &=\tfrac16v^3\partial^3+(vv_2+\tfrac12a_1v^2)\partial^2\\
     &\hspace{2em}+(v_3+a_1v_2+a_2v)\partial+a_3 .
 \end{aligned}                                                \tag{1607a}
$$
这些式子同时保留了 $Y_3$ 与 $Y_2$ 的精确乘法关系。

## G1607b　最高次数的母函数

记 $A_0(z)=1+\sum [w^r]a_r\,z^r,\ B(z)=1+\sum [w^{r+1}]v_r\,z^r$，各取至三次。代 $z=sw$，它们分别表示 $A$ 和 $V/w$ 的各层最高允许项。对任意整数 $x$，$[s^r]A V^x$ 的次数至多 $x+r$，在该次的系数为 $[z^r]A_0 B^x$。这对负整数也成立，因为取固定层只涉及有限个二项式系数。

按 (1607) 的三个上界，取 $x=N$ 有 $A_0 B^N\equiv1\bmod z^4$。故 $L_i$ 作用在 $w^x$ 上的 $w^{x+i}$ 系数恰为
$$
                      P_i(x)=[z^i]B^{x-N},\quad i=2,3 .
$$
高阶项的运算只依赖有限截断，未假设 $Y$ 在有限点单值。
