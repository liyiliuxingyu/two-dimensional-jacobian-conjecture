# 两种情形都落在三与四之间

## G1215a　三阶

由 G1212，$e=d+\delta$，$f=d^2+bd+j_0$，$Tf=P_0(d-z)(2d+b)$。在 $d^3-ef-Tf=0$ 比较二、一次和常数项，得
$$
 \begin{gathered}
    b+\delta+2P_0=0,\quad
    j_0+b\delta+P_0(b-2z)=0,\qquad
    \delta j_0=P_0 b z .
 \end{gathered}
$$
再用 $j_0=-\lambda P_0 z\ne0$ 得 $b=-\lambda\delta$。消元得
$$
        \frac{b^2}{j_0}=\frac{4+2\lambda}{1+\lambda}
                  =2+\frac2{1+\lambda}\in(3,4),
$$
因 $0<\lambda<1$。这是有理数，违反 (1214)。

## G1215b　四阶

由 G1213，$d^4-ef-Tf=j^2-\delta f-Tf$，于是
$$
   b^2-\delta-2P_0=0,\quad 2bj_0-\delta b-P_0(b-2z)=0,\quad
                 j_0^2-\delta j_0+P_0 b z=0 .
$$
用 $P_0z=\lambda b j_0$，将第二式除以 $b$，第三式除以 $j_0$。取第二式的两倍减去第三式和第一式，得
$$
           (3+4\lambda)j_0-(1+\lambda)b^2=0 .
$$
这里第一式贡献 $-b^2$，不可省略。故 $b^2/j_0=4-1/(1+\lambda)$ 也是介于三和四之间的有理数，矛盾。合并 (1206) 得
$$
     \boxed{\quad \text{G905 下}\quad
           u=2,\qquad M=2\ \text{或}\ 4,\qquad q\ge3 .\quad}     \tag{1215}
$$
本结果没有排除最后两组，亦未推广到其他首次分拆。
