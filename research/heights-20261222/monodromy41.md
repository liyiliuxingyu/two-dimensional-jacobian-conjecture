# 与旧单值群结论的衔接

## G1339a　固定次数比的最小性

从本节起，除非另作说明，固定 $p,q$ 后使反例的 $A+B$ 最小。令
$$
  \begin{gathered}
    L_0=\mathbb C(X,Y),\quad K_0=\mathbb C(P,Q),\quad
      \Gamma=\operatorname{Aut}_{K_0} L_0,\\
      g=|\Gamma|,\qquad M=[L_0^\Gamma:K_0],\qquad D=gM .
  \end{gathered}
$$
这里的 $M$ 不带下标，区别于 (1334) 的混合投影次数。由 [G345](../contact-20261220/cyclic20.md)，$\Gamma$ 循环，固定域对 $K_0$ 无真中间域。由 [G368c](../orbits-20261220/crossing21.md)，这个本原层有两条在共同标号下支撑不交的非恒等经线，故 $M\ge4$。由 [G371](../orbits-20261220/giant21.md) 其群含 $A_M$。

## G1339b　位移核

当 $g>1$，由 [G367](../orbits-20261220/each21.md) 保证各横极轴的商轴仍分歧，于是 [G373](../orbits-20261220/small21.md) 适用。把 $D$ 张覆盖分成 $M$ 组，每组用 $\mathbb Z/g$ 标号，原单值群投影满到上述本原群，投影核含
$$
        \Delta_g=\{(v_i)\in(\mathbb Z/g)^M:\ \sum_i v_i=0\} .
$$
在同组里群作用保留标号差。在不同组上，本原群的二重传递性可先移动任意有序组对。然后用两组上的指定平移及第三组上的补偿，分别调整两个标号。因此所有不同组的有序点对在同一轨道内。$g=1$ 时直接由二重传递性得到相同结论。
