# 对倒根的每一组作围道积分

## G2525a　一个足够大的显式条件

仍取 G317 的 $a,b,p,q,i$。本节给出粗但可算的充分界。令
$$
       \delta_*=\frac1{8(K+1)g^2},\qquad
              q> ib\left[1+(K+1)(1+\delta_*^{-K})\right].    \tag{2525}
$$
缩放 $z$ 后记
$$
          U(z)=z^a A(1/z),\qquad V(z)=z^b B(1/z),
$$
使这两首一式的根都在闭单位圆内且至少一个在圆上。由首式等式
$$
     q\frac{U'}U-p\frac{V'}V
            =\frac{i}{z}\left(1-\frac{U(0)V(0)}{UV}\right).
$$
右端在原点的极点可去。

## G2525b　整数的绝对值小于一

以所有根和零点为中心作同半径开盘，半径 $\eta\in(\delta_*,2\delta_*)$，避开边界相切及三圆交点的有限例外。对每个连通块按正向边界积分，包括内边界。总边界长至多 $2\pi(K+1)\eta$，边界上 $|z|\ge\eta,\ |UV|\ge \eta^K$。若块内两组根数为 $s,t$，则
$$
      |qs-pt|\le i(K+1)(1+\delta_*^{-K}).
$$
于是由 $q(bs-at)=b(qs-pt)-it$，得 $|bs-at|<1$。这就迫使 $bs=at$。各块只要含根，根数就必为
$$
                    (s,t)=(a h/g,b h/g),\qquad h\ge1 .
$$
$h$ 在这些块上之和为 $g$。
