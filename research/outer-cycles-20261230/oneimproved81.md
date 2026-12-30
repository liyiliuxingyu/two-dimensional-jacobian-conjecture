# 一次分支的同像参数对再增加

## G5121a　有限次数的界

令 $Z\ge0$ 由 $2H=Z(Z+1)$ 唯一确定。因 $R(R-1)\le2H$，有 $R\le Z+1$。在 G5120 第一行中用 $K=6q,\ d=6q+3,\ U=4q$，得
$$
 \begin{aligned}
   32H+12qR&\ge8q^2-20q-6,\\
   (8Z+4+3q)^2&\ge41q^2-104q-8 .
 \end{aligned}
$$
这一界在小次数可能弱于 [G5058](../ramification-traces-20261230/manycoincidences80.md)，应取两界的较强者。若 $U$ 有更好的界，可直接回到 G5120。

## G5121b　无界序列上的改进

故在任何可能的 $q\to\infty$ 实例序列上，
$$
  \liminf Z/q\ge(\sqrt{41}-3)/8,\qquad
  \boxed{\liminf H/q^2\ge(25-3\sqrt{41})/64.}
$$
这比 [G5058](../ramification-traces-20261230/manycoincidences80.md) 的 $(3-2\sqrt2)/2$ 大。比较时等价于 $64\sqrt2>71+3\sqrt{41}$，平方后等价于 $2782>426\sqrt{41}$，再平方即得。又 $\sum_y(r_y-1)\ge Z$，因该和的平方至少为各项平方的和。这两个下界分别限制无序对数与正规化参数的总损失，不能把前者作为不同像点个数。
