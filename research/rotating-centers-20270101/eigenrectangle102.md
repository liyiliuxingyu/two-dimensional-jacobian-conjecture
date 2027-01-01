# 保留目标旋转的矩形归约

## G6775a　比较两个纵次数

对 $(z,u)$ 先用 [G247](../rulings-20261219/rectangle18.md) 的源变换取得双矩形，不先做目标消项。由 G6773，选定长边 $x$ 与 $T$ 相差一次。相应短坐标必为 $w$ 的非零常数倍加底多项式。此后用 $U,V$ 表示两个目标，其中 $U$ 不变，$V$ 乘 $\zeta$。取 $dV\wedge dU=dy\wedge dx$。令 $N=\deg_y U,\ M=\deg_y V$，有
$$
                         e\mid N,\qquad M\equiv1\pmod e .
$$
矩形归一中若总次数比为整数 $k$，只能是 $U$ 在上，因为 $M$ 不是 $N$ 的倍数。此时 $N=kM$，故 $e\mid k$。减去常数乘 $V^k$ 保持旋转律。按 [G247](../rulings-20261219/rectangle18.md) 的最高齐次式论证，重复消项可行且总次数严格下降。

## G6775b　允许两种长短方向的目标次序

不交换目标名称。消项后取
$$
          (pA,pB),\quad(qA,qB),\quad
           p,q>1,\quad\gcd(p,q)=1,\quad A>B\ge2
$$
为两个矩形顶点及条件。此处容许 $p<q$。由 $qB\equiv1\bmod e$ 可知
$$
                e\mid p,\quad\gcd(e,qB)=1,\quad qB\equiv1\bmod e .
$$
因此固定目标方向的指数 $p$ 必含旋转阶的全部因子。不能无条件重排成 $p>q$ 而同时保持第一个目标不变。
