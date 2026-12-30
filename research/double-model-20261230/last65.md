# 两种基本变换与尾部平移

## G3828a　写成正向操作

仍取 $f=WQ^2-\beta Q,\ S=Q D(f)$。固定 $S$ 的操作记为 $A_P$，其中 $P\ne0,\ P(0)=0$，新变量加下标一。
$$
 \begin{aligned}
   f_1&=f+P(S),\quad D_1=D,\quad \beta_1=\beta-D(0)P'(0),\\
   Q_1&=S/D(f_1),\quad W_1=f_1/Q_1^2+\beta_1/Q_1,\\
   J_1&=J D(f)/D(f_1).
 \end{aligned}
$$
固定 $W$ 的操作记为 $C_R$，其中 $R$ 为多项式。其公式为
$$
 \begin{aligned}
  Q_1&=Q-R(W),\quad W_1=W,\quad \beta_1=\beta ,\\
              D_1(T)&=D(T+\beta R(0)),\qquad J_1=J .
 \end{aligned}
$$
等号右边的有理函数都要用反变换写在新变量中。相邻同种操作按参数相加，零操作删去。

## G3828b　先去尾再定次数

若最后是 $C_R$，将 (3826) 代回前一组变量，变为
$$
                 B_{\rm old}=B-WR,\qquad
                 F_{\rm old}=F-2BR+WR^2 .
$$
$G$ 与 $2B(0)=-\beta$ 不变。因此下文在检验 $\deg B$ 前先去尾。最初的 $C_R$ 不改 $J=1,\ D_0,\ \beta=0$，可吸收到原平面的坐标中。只有这类操作时 $J$ 为非零常数，已被 G3827 排除。

当 $a\ge2$，只用上述两种操作，化简后始末都为 $A_P$，中间的 $C_R$ 可以有非零常数作参数。下一节处理 $a=1$。
