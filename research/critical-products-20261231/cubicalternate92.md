# 直接用三个系数复核三次模型

## G6005a　不预设外层有两个临界值

独立复算 G5997b。令外层首一且无二次项，用参数仿射变换使 $S=\mu+\lambda z,\ z=u^2,\ \lambda\ne0$，且 $X$ 首一。必要时改 $Y$ 符号。于是
$$
    X=z^3+bz^2+cz+k,\quad Y=uD(z),\quad
    X^3+A X-zD^2=\lambda z+\mathrm{const} .
$$
这里 $D$ 首一四次。自八次至五次逐项消去得
$$
\begin{aligned}
 D={}&z^4+\tfrac32 b z^3+(\tfrac38 b^2+\tfrac32 c) z^2\\
     &+(-\tfrac1{16}b^3+\tfrac34 b c+\tfrac32 k)z\\
     &+\tfrac3{128}b^4-\tfrac3{16}b^2c+\tfrac34 b k+\tfrac38 c^2 .
\end{aligned}
$$
三次项唯一确定 $A$。令 $N=b^2-4c$。去掉 $A$ 后，四次和二次系数分别为
$$
  -3N(bN+16k)/128,\qquad
  N(25b^5-128b^3c+408b^2k+112bc^2-480ck)/1024 .
$$

## G6005b　逐个排除零因子

一次系数也含 $N$，见 G6006a，故 $N\ne0$。由四次系数 $k=-bN/16$，代入二次系数得到 $-b N^3/2048$，故 $b=k=0$。此时
$$
          A=c^3/8,\quad \lambda=-c^4/64,\quad c\ne0 .
$$
特别 $A\ne0$ 是消元的结论。余下常数差为零。$A=-3$ 时恢复 [G5543](../separated-heights-20261231/cubiccase86.md) 的三个等价尺度，$c=-6$ 时恢复 [G5545](../separated-heights-20261231/modelthree86.md)。
