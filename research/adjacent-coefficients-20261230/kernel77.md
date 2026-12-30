# 两个相互联系的 Hankel 矩阵

## G4801a　从一个卷积出发

设 $K$ 为有序域，有两列 $u_n,b_n$ 满足
$$
 b_0=1,\qquad b_{n+1}=\sum_{i=0}^n b_{n-i}u_i,\qquad
                       u_n=\frac{b_n}{2n+1}.
$$
[G4714](../odd-obstructions-20261230/renewal76.md) 中 $u_n=a_{n+1}$。设 $U(x),B_0(x)$ 分别为这两列的普通生成函数，则 $B_0=1/(1-xU)$。以下只需形式幂级数。

对序列 $f$ 记 $H_s(f)=(f_{i+j+s})_{i,j\ge0}$，用 $H_s^{(n)}$ 表示左上角 $n$ 阶子阵。目标是对两序列、所有 $s\ge0,\ n\ge1$ 证明严格正定。

## G4801b　用差商取得两个核

把矩阵项乘 $x^i y^j$ 后相加。由 $B_0$ 的倒数表达式得
$$
\begin{aligned}
 \frac{B_0(x)-B_0(y)}{x-y}
 &=B_0(x)B_0(y)\frac{xU(x)-yU(y)}{x-y},\\
 \frac{xB_0(x)-yB_0(y)}{x-y}
 &=B_0(x)B_0(y)\left(1+xy\frac{U(x)-U(y)}{x-y}\right).
\end{aligned}
$$
两个左端分别是 $H_1(b),H_0(b)$ 的生成函数。所有差商均按单项式直接相除，不涉及 $x=y$ 处的数值。
