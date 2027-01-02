# 每个像点还有一个片数限制

## G5120a　保留单点约束到最后

如 [G5057](../ramification-traces-20261230/clustercount80.md)，令 $r=r_y$，$a$ 为该像点各参数前三级驻点阶之和，$b$ 为余下阶之和。此处 $b$ 是计数，$M_y=r+a+b$。记 $R=\max r_y$。有
$$
  0\le a\le3r,\qquad b\ge0,\qquad 2r+a+b\le d.
$$
先算 $(r+a)(r+a-1)\le16r(r-1)+4a$，因为 $a(2r+a-1)\le 5a(r-1)+4a$。加上 $b$ 后增加的量为
$$
         b(2r+2a+b-1)\le b(d+3R-1).
$$
这个估计用到单点上能出现的原像总数。若先把 $b^2$ 独立放大，可能同时容许在该点无法并存的 $a,b$。

## G5120b　同时保留两种估计

记 $H=\sum_y\binom{r_y}2$，$B=\sum_y b$，有 $0\le B\le U$，$\sum_y a=K-B$。求和得
$$
 \begin{aligned}
       T&\le 32H+4K+(d+3R-5)B,\\
       T&\le 32H+4K+(8R-5)B+B^2 .
 \end{aligned}
$$
第二行用 $2r+2a\le8R$ 和 $\sum b^2\le B^2$。两行右端对 $B$ 都递增。还可以把左边换成 G5117 的完整正项和。
