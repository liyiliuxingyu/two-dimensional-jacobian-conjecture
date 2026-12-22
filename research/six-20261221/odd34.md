# 只保留奇次系数的三个恒等式

## G832a　变量及参数

独立从 G830 出发。写 $x=W,\ \theta=x\,d/dx,\ L=Q+B/x$，并置
$$
 \begin{aligned}
    G&=F-B^2/x,\quad R=x^2G',\qquad g=-3B-1,\\
    H_i&=3B^2+2B+c_i x,\\
    K_i&=-B^3-B^2-c_i x B+x^2 .
 \end{aligned}                                                \tag{832}
$$
于是 $U=xL^2+G$ 且 $P_i=xL^3+gL^2+(H_i/x)L+K_i/x^2$。写出 $V$ 在 $L$ 中的奇次部分
$$
                      V_o=x^2 L^5+C L^3+(E/x^2)L .
$$
$V_o$ 的行列式只给偶次项，而 $V$ 的偶次部分只给奇次项。比较六次项得恒等式，四次、二次及常数项依次给
$$
 \boxed{
 \begin{aligned}
       (3-2\theta)C+5R &=g^2+H_1+H_2,\\
       (5-2\theta)E+3CR&=H_1 H_2+g(K_1+K_2),\\
                      E R&=K_1 K_2 .
 \end{aligned}}                                              \tag{832a}
$$
此处 $(3-2\theta)C=3C-2xC'$，符号由 $U_x V_L-U_L V_x$ 决定。

## G832b　没有隐藏的有理分母

$C,E$ 直接展开时只知为 Laurent 多项式。由第一式，$3-2\theta$ 在所有整数次幂上的乘子均非零，所以 $C$ 没有负次项；第二式同理。定义立刻给
$$
      B(0)=-1/2,\qquad R(0)=1/4,\qquad R'(0)=0 .             \tag{832b}
$$
再取 (832a) 的常数项，得到 $C(0)=-1/2,\ E(0)=1/16$。这里只留下对 $B,C,E,R$ 四个单变量多项式的方程。还须检查能否补足 $V$ 的偶次部分。
