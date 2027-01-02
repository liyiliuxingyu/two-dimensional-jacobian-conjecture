# 不经三个微分算子重算行列式

## G4209a　每个指数只选一次

对 $V$ 的项 $vY^{3-f-r}X^r$ 和误差的项 $eY^{p-j-n+l}X^{n-l}$，取 $dY\wedge dX$ 的系数。若要输出 $Y^{p+1-i}t^{n-k}$，必须有
$$
   j=i-f,\qquad l=k+r-1 .
$$
乘上 $ve$ 的行列式为
$$
       (3-f-r)(n-l)-r(p-j-n+l).
$$
形式 Laurent 单项式的负指数也服从这个规则。$Y^{p-j}J_j$ 来自 $V$ 的幂，所以计算非齐次项时只要用 $E_j$。

## G4209b　误差的两个边界

按 [G4161](../mixed-cubic-20261230/leadingfour69.md)、[G4162](../mixed-cubic-20261230/matchfive69.md) 和 [G4178](../mixed-cubic-20261230/twoestimates69.md)，逐列有
$$
 \begin{array}{c|rrrrrrrr}
       j&0&1&2&3&4&5&6&7\\\hline
   n-\operatorname{ord}_t E_j\ \text{上界}&-1&-1&0&1&2&3&3&4\\
   n-\deg P_j\ \text{下界}&1&2&2&3&3&4&4&5
 \end{array}
$$
最后两列只用于 $a=1$。若 $l$ 大于第一行对应值，误差项为零。若小于第二行对应值，则 $e=-J_{j,l}$。对下章所取的七个位置，两条判据至少命中一条。[bracket70.py](bracket70.py) 逐项检验，不在两条界限之间猜测误差的符号。
