# 根指数较小时的轴外零点

## G3547a　逐项计入

取 $0<b<d,\ \rho=0$。由 G3532，$Z=c'P^C Q^{-D}$，$dD\le(d-b)B,\ dC\le(d-b)A$。用 G3534b、G3535a 的两轴计算，$P$ 上 $u=0,\ v=C=\gamma$，$Q$ 上 $u=-k=-B/d,\ v=-l=-(bk+D)$。其中 $0<l\le B$，而 $0\le\gamma<A$。若 $C=0$ 或 $\nu(J)$ 沿 $P$ 没有变化，则 $J/S$ 为目标单项式，矛盾。故有最大实际根重数 $R\ge2$，并有 $d\ge R+1,\ A>\gamma\ge R,\ B\ge d$。

由 G3546 而非 G3534a 的轴外计算，
$$
 \begin{gathered}
       S\sim W Q^{-k},\qquad Y\sim W^b P^\gamma Q^{-l},\\
       \deg(Y/J)\ \ge (b-1)\deg W+(B-l)q+\gamma p/R .
 \end{gathered}
$$
确实 $P$ 上 $Y/J$ 的阶为 $\gamma/n$，$n$ 是相应的重数。又 $\deg S\le0$，否则 $f$ 独占最高次。故 $\deg W\le kq$。

## G3547b　仍能承担损失

令 $T=Ap=Bq$。则
$$
  2\deg(Y/J)-\deg Y
       \ge T-(1-2/R)\gamma p+(b-2)\deg W .
$$
最后一项至少 $-T/d$，而 $\gamma p\le(1-b/d)T\le(1-1/d)T$。用 G3536a 的不等式取 $a=1$，整个下界仍至少是 $p+q$，与 [G3464](../axis-20261229/logarea60.md) 矛盾。这样就补上了当 $b>1$ 而 $S$ 仍能在轴外有零点时的额外因子。
