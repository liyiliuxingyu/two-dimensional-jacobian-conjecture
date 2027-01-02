# 首个正层在一次分量上的取值条件

## G2370a　先看前 r 层

假定存在 G2369b 的分量。设前 $r$ 层中有非零层，取最早一层 $l$，写 $(C,D)=(A_l,B_l)$ 及 $u=p+q-l$。置
$$
             V=qBC-pAD,\qquad W=A'D-B'C .
$$
G2369 的右端尚无修正。按 [G2250](../mixed-traces-20261227/invariants51.md)，
$$
 \begin{aligned}
          V'+u W&=0,\\
    \Lambda z^{K-1} C&=A'V+pAW,\qquad
    \Lambda z^{K-1} D=B'V+qBW .                              \tag{2370}
 \end{aligned}
$$
$V(0)\ne0$。否则 $V$ 若有最低次 $j\ge1$，则 $j\le K-1$，$W$ 从 $j-1$ 次开始，使第二行第一式低次不符。若 $V=0$，则 $W=C=D=0$。故非零解除以 $V(0)$ 后唯一。线性系统系数在 $K_0$，因此这样归一化后 $C,D$ 都在 $K_0[z]$。

## G2370b　第一处位移

在一次分量上两个目标分别等于 $\widetilde X(0,w/c),\widetilde Y(0,w/c)$。逐阶比较，因 $x\ne0$ 且 $A'(x),B'(x)$ 不同时为零，$z-x$ 在第 $l$ 层以前为零。令 $\xi$ 为该层系数，则原来未除以 $V(0)$ 时有
$$
  C(x)+\xi A'(x)=C(0)c^l A(x),\qquad
  D(x)+\xi B'(x)=D(0)c^l B(x).
$$
消去 $\xi$，得
$$
              W(x)=c^l S(x),\qquad
     S=D(0) A'B-C(0) B'A .                                  \tag{2370a}
$$
两边可再同时除以 $V(0)$，因此这个条件不含未知标量。
