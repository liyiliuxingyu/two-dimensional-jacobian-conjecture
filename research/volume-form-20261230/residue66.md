# 两个留数确定初始参数

## G3925a　固定 S 求留数

固定一般 $S$，记 $u=1/Q=D(f)/S$，则 $W=fu^2+\beta u$。沿 $D$ 的根 $c$，$u$ 的零阶为 $l_c$。直接计算
$$
 \begin{aligned}
       W\,dQ&=-f\,du-\beta\,du/u,\\
       WQ\,dQ&=-f\,du/u-\beta\,du/u^2 .
 \end{aligned}
$$
第二行末项为全微分，留数为零。两行的留数分别为 $-\beta l_c$ 与 $-c l_c$。$\epsilon=0$ 时，至少有一个根，G3924 迫使 $\beta=0$，进而 $D(0)\ne0$。$\epsilon=1$ 时，所有根均为零，故 $D(T)=T^a$ 且 $\beta\ne0$。

## G3925b　排除高阶节点

当 $\epsilon=1,\ D(T)=T^a$ 时，取 $u=\xi^a,\ S=\eta^a,\ f=\xi\eta$。四个生成元为
$$
  W=fu^2+\beta u,\qquad WQ=fu+\beta,\qquad f,\qquad S .
$$
在 $\xi=\eta=0$ 若 $a>1$，这些函数的一阶微分都为零，因而 $dV\wedge dU$ 为零。另一方面
$$
       C Q\,dW\wedge dQ=-C\,dS\wedge df/S
                        =C a\,d\xi\wedge d\eta .
$$
等式先在稠密开集成立，末式在原点非零，矛盾。因此只能 $a=1$。这次无需从局部基本群判断奇点是否在真轴上。
