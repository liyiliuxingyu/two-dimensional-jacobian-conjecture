# 一次分离的完整局部存在性

## G1024a　给定数值

固定 $N\ge2,e\ge1$ 以及互素正整数 $b,d$。存在满足 G1004、一次分开全部根且 $\rho=b/d$ 的形式对，当且仅当
$$
 \begin{gathered}
      b\mid e,\qquad d\mid N\ \text{或}\ d\mid N-1,\qquad
                         m=1+de/b-N\ge1,\\
       m=1\quad\text{或}\quad (N\nmid m\text{ 且 }m\nmid N).
 \end{gathered}                                                \tag{1024}
$$
在成立时，总可选一对加权齐次多项式，雅可比恰为 $s^{e-1}$。这个存在性只给出某个有这些数值的参数，不指定轴上原有的全部系数。

## G1024b　证明

必要性由 G1013、G1023 得到。反之，取 $n=N,\ell=N+m,\ D=d$。若 $d>1$，按 $d\mid N$ 或 $d\mid N-1$ 选无零根或恰有一个零根的分组。由 G1020 有全为单根的 $F$ 和相应的 $L$。置 $Q=L/F$，则
$$
                NFQ'-m F'Q=N .
$$
在 $z=v/s^\rho$ 中取
$$
       A=s^{N\rho}F(z),\qquad
       B=\frac{s^{m\rho}}{N\rho}Q(z) .
$$
$F,Q$ 的各项次数分别同余于 $N,m$ 模 $d$，故上式为多项式。直接求导给雅可比 $s^{(N+m-1)\rho-1}=s^{e-1}$，而 $F$ 无重根，所要的分离只发生一次。

例如 $N$ 为素数时，G1011b 已经排除多次分离，(1024) 即给出全部可能的分离阶。
