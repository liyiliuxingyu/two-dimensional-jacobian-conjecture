# 以同一个变量压缩整层的支撑

## G7738a　写成降次系数

固定 $i$，对 $3i$ 作带余除法，写
$$
             3i=nq+d,\qquad 0\le d<n,\qquad
             \epsilon=\mathbf 1_{\{d=0\}} .
$$
设 $x=p^{-n}$，$A=p^{3u}f(x),D=p^{3v}g(x)$。记本层右端 $J=-J_{\rm old}$。按 [G7720](../six-layers-20270102/rowdimension113.md) 的计数，可写
$$
 \begin{aligned}
   U&=p^{3u-d}U^\sharp(x),\quad V=p^{3v-d}V^\sharp(x),\\
   J&=p^{3S-1-d}Y(x),\qquad Q=p^{3S-d}Z(x).
 \end{aligned}
$$
这里 $Q=uAV-vDU$。$Y$ 用作右端的系数多项式，以下不再用作欧拉导数的记号。

## G7738b　四个系数列的长度

$U^\sharp,V^\sharp$ 最多有 $m+\epsilon,b+\epsilon$ 个位置，$Y,Z$ 各有 $N+\epsilon$ 个位置。从常数项开始编号。$Z$ 的上界来自 $\operatorname{ord}_0 Q\ge2$。若 $d=0$，最末项 $Z_N$ 就是 $p^2$ 的系数。若 $d>0$，$3S-d-nN=2-d<2$，所以此末项必须省去。

由于 $L=S-i>0$，有 $3L=2+n(N-q)-d>2$，故 $q<N$。层内唯一的特殊位置始终在 $0,\ldots,N-1$ 之中。
