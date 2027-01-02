# 缩小允许的次数范围

## G5250a　不需要无穷展开的低次项

沿 $w_0,2/b$ 在无穷取 $\deg_b/4$ 计次。这个次数在 $w$ 的有理函数上等于 $\deg_\infty$。由 $z\ge1$，有 $\deg_b(Y^\circ)/4=z$。由 [G4958](../shift-relations-20261230/centernormal79.md)、[G4963](../shift-relations-20261230/fourdenom79.md)、[G5061](../ramification-traces-20261230/evensetup80.md)，
$$
 \begin{array}{c|rrrrrrr}
     &A&h&v&p&E&K&F\\\hline
    \deg_\infty&2j&3j&z+2-2j&j+t&j+2&2+2z-3j&t
 \end{array}
$$
将表代入 G5249b。令 $d_*=3j+2+4z$，含 $AE,Ahv,h^2K,Ap^2$ 的四项次数均为 $d_*$，其余项严格更低。除去 $A^\circ$ 得
$$
                      \deg_b M\le4(j+2+4z).
$$
即使这四项还有抵消，上界也成立。

## G5250b　用有限长度扣去两份公因式

比较 $2\deg_b g$ 和 $\deg_b M$，得到
$$
     0\le\deg_b\Xi\le 4(j+2+4z)-2(5j+t-2)=12z+10-5j .
$$
于是
$$
                        \boxed{5j\le12z+10}.
$$
在 $z>0$ 时此上界严格改进 [G4966](../shift-relations-20261230/thirddivdiff79.md) 的 $9j\le28z+18$ 所给的实数上端点。这里没有用单中心条件、伴随曲线的不可约性或任何有限个矩阵的计算。
