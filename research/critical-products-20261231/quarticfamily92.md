# 单独分类四次六次的全部三次元模型

## G6021a　保留一个自由参数

先把 G6020 的例外连同非常数 $P$ 一起核对。若 $(q,m,d)=(2,3,2)$ 且有三次元，由 G6015 在 $K$ 中对 $y$ 配方，再平移 $z$，可使
$$
                 T=X^3+A X-Y^2
$$
有次数三。令 $X,Y$ 分别首一，平移参数消去 $X$ 的三次项。可先用参数尺度调首一，再改变 $Y$ 符号。写 $X=u^4+b u^2+c u+k$。从 $T$ 的十一次至六次，得
$$
\begin{aligned}
  Y={}&u^6+\tfrac32 b u^4+\tfrac32 c u^3+
       (\tfrac38 b^2+\tfrac32 k)u^2+\tfrac34 b c u\\
     &-\tfrac1{16}b^3+\tfrac34 b k+\tfrac38 c^2 .
\end{aligned}
$$
五次系数是 $3c(4k-b^2)/8$。若 $c=0$，则 $T$ 偶，不可能。故 $k=b^2/4$，四次再给 $A=3bc^2/8$。

## G6021b　反向验证全部模型

写 $D=u^2+b/2$，则
$$
 \begin{aligned}
   X&=D^2+c u,\qquad
   Y=D^3+\tfrac32 c u D+\tfrac38 c^2 ,\\
   T&=-c^3(8u^3+12b u+9c)/64 .
 \end{aligned}
$$
任取 $b\in\mathbb C,\ c\ne0$ 都成立。因为四与三互素，函数域为 $\mathbb C(u)$。$b=0$ 给 G6014。这里列出的是覆盖全部模型的一族，并未按各类平面变换再判重。
