# 从允许低重根的原始首系数重算

## G7408a　固定本卷的几何前提

沿用 [G247](../rulings-20261219/rectangle18.md) 的普通矩形 $F,G$，纵次 $uB,vB$，$u>v>1$ 互素。设有至少两个不同纵首根，每个高重根都在 [G7297](../local-quotients-20270102/descendingpath108.md) 的局部下界取等且 $\gamma=3$。由 [G7303](../local-quotients-20270102/modulusthree108.md) 和 [G7304](../local-quotients-20270102/commonprefix108.md)，
$$
  B=3k,\quad\mu=3k-1,\quad
  u=k+a_0\mu,\qquad v=k-1+a_0(\mu-3),\qquad a_0\ge0 .
$$
$k,a_0$ 均为整数。每个高重根的首根重数为 $3\mu$。若没有低重根，先查 [G7404](../root-jets-20270102/costbound109.md) 的条件排除。现在只在低重根非空时研究新约束。

## G7408b　两个互素的多项式

记高、低重根集为 $I,J$，$R=|I|\ge1$。对 $a\in J$，由 [G281](../square-20261219/finite19.md) 和 [G7304](../local-quotients-20270102/commonprefix108.md) 有 $A_a=3j_a$，$1\le j_a\le k-2$，故 $k\ge3$。令
$$
 h=\prod_{c\in I}(x-c),\quad H=h',\qquad
 N=\prod_{a\in J}(x-a)^{j_a},\quad T=\deg N .
$$
缩放目标后，其纵首系数分别为 $(h^{3\mu}N^3)^u$ 与 $(h^{3\mu}N^3)^v$。由 [G7308](../local-quotients-20270102/manycenters108.md)，
$$
          \ell_\infty=A/B=3R-D,\qquad D=(R-T)/k\in\mathbb Z .
$$
此处不事先规定 $D$ 为正。非零的有理函数可以在无穷处有零点，后面保留这一可能。
