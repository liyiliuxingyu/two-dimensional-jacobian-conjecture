# 反代回原线性算子

## G7743a　微分恒等式的修正号

由 [G7715](../six-layers-20270102/inversepair113.md) 及 [G7742](returnedright114.md)，
$$
     A'P_v-D'P_u
       =\gamma p Q'+(vA'D-uAD')J=\gamma p(Q'-J).
$$
置 $U=P_u/(L\gamma p), V=P_v/(L\gamma p)$。上一章的重新组合先给 $Q=uAV-vDU$，本章的等式再给 $Q'=J+L(A'V-D'U)$。与 [G7713](../six-layers-20270102/auxseries113.md) 对照即得
$$
                         \mathcal L_i(U,V)=J .
$$

## G7743b　等价性与自由坐标

所以 [G7740](descentq114.md) 特殊行通过、[G7722](../six-layers-20270102/omitfirst113.md) 对偶行通过、原非齐次方程可解三者等价。所有解都由 $Z_q$ 以及存在时的 $Z_N$ 唯一决定。对应的系数提取不需要除以任何待定低层参数。

这也给出一个精确的回读办法。程序可以先由 $Z$ 求两个分量，再用 $uAV-vDU$ 重算 $Q$，同时将两分量代回雅可比方程。只核对一次三角递推本身，无法发现递推与原方程之间的符号差错。
