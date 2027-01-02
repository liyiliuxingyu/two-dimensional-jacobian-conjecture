# 直接求导所需的有限范围

## G7592a　次数边界

若 $h$ 中取次数 $3-m$ 的项，$H$ 中取次数 $j$ 的项，则 [G7591](detfour112.md) 高次公式所得次数是 $j+1-m$。对 $0\le i\le5$，要有 $j+1-m=3-i$，故
$$
                j=2+m-i,\qquad 3\le j\le15,\qquad m\le13+i\le18 .
$$
因此这里确实只需 $w$ 至十八次。前五列直接在 [G7561](../quadratic-edge-20270102/secondroot111.md) 的五项上分别求导，只需 $w$ 至五次。

## G7592b　核乘程序中采用的六列

按同一行提取规则，从以下六个 Laurent 式取系数，
$$
 \begin{aligned}
    &3\epsilon^2 qh'+\kappa^2 q^2 h''/2,\quad
      -2\epsilon h'-\kappa q h'',\quad h''/2,\\
    &h',\qquad 2h/5-q h',\qquad (hH'/5-Hh')/q .
 \end{aligned}
$$
按排列定义对 $6!=720$ 项分别求积并带符号相加。[G7590](gapfour112.md) 的七个多项式与行列式依次有
$$
                        70,\ 89,\ 116,\ 146,\ 186,\ 230,\ 288,\ 840
$$
个非零单项式。支持个数是运行时的交叉核查，不能代替实际系数。
