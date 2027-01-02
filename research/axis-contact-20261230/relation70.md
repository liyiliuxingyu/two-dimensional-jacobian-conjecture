# 二次加高幂的像空间

## G4227a　分开奇偶

取 $V=X^2+Y^s,\ s\ge3$，权 $(s,2)$。它没有重因子，$\mathcal L=2X\partial_Y-sY^{s-1}\partial_X$。每个多项式唯一写为 $A(V,Y)+XB(V,Y)$。在这组坐标中
$$
  \mathcal L A=2X A_Y,\qquad
  \mathcal L(XB)=2(V-Y^s)B_Y-sY^{s-1}B ,
$$
右端偏导固定 $V$。故任一关于 $X$ 的奇多项式都在像中。在偶部分记 $F\equiv G$ 表示差属于 $\mathcal L$ 的像。这是 $\mathbb C[V]$ 模上的等价关系，不能随意乘 $Y$。

## G4227b　偶部分的唯一余式

对 $j\ge0$ 有
$$
               (2j+s)Y^{j+s-1}\equiv 2j VY^{j-1} .
$$
当 $j=0$ 时右端取零。于是偶部分模像有唯一余式
$$
                        \sum_{i=0}^{s-2} A_i(V)Y^i .
$$
存在性只要按 $Y$ 次数下降。唯一性来自任一非零 $B$ 若关于 $Y$ 次数为 $j$，则 $\mathcal L(XB)$ 的 $Y$ 次数恰为 $j+s-1$。特别纯幂 $Y^N$ 在像中恰当 $s\mid N+1$。其余情形最终系数均为正有理数。
