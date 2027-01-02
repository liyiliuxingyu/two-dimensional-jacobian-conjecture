# 用外积容纳全部轴外零点

## G3536a　保留轴外损失

按 [G3464](../axis-20261229/logarea60.md) 的总次数界，左侧是
$$
              \deg X+\deg Y-2\deg J=2\deg M_*-\deg Y .
$$
记 $T=Ap=Bq$，由 G3535，
$$
 \begin{aligned}
  2\deg M_*-\deg Y
     &\ge (2B-l)q-(1-2/R)\gamma p-\deg W\\
     &\ge T-(1-2/R)\gamma p-T/(ad) .
 \end{aligned}
$$
又 G3534 给 $\gamma p\le(1-b/(ad))T\le(1-1/(ad))T$。因 $R\ge2$，所以上式至少
$$
                  \frac{2T}R\left(1-\frac1{ad}\right)
                       \ge\frac{2T}{R+1}\ge p+q .
$$
第二步只需 $ad\ge R+1$，第三步用 $A,B\ge R+1$。这严格超过 $p+q-2$。

## G3536b　适用区间

由此排除零权且 $0<b<ad$。当 $b=\ell=1$ 时，$W$ 可以只选 $X+f(0)$ 的部分零点。证明没有把所有这类素因子同时分给同一个根，也没有要求 $P^A$ 与 $Q^B$ 在无穷处的首项不相消。这里起作用的是 (3535) 和 $\gamma$ 的严格上界同时留下了同样大小的次数余量。
