# 两个方向之间的精确费用

## G6053a　分成固定项和可变项

置
$$
   k=\sum_{\zeta\ne1}l_\zeta-n^2,\qquad
                  R(t)=\sum_{\zeta\ne1}(t-l_\zeta)_+ .
$$
这里 $x_+=\max(x,0)$，在负无穷取零。对 $0\le\rho\le1$，用 $l_\zeta\ge1$ 在 G6052 中拆开各项，有
$$
 \boxed{\quad
 D_H(\rho)=n\deg A_*+\frac{d}{n}(k+\rho)
               +\frac1n\sum_i\big((s_i-\rho)_++R(s_i)\big).\quad}
$$
特别给出 $\deg_X,\deg_Y$ 及中间一切正权的同时下界。固定 $\rho$ 时，达到下界等价于每个 $s_i\le\rho$。

## G6053b　与横向参数一致

[G1335](../heights-20261222/groups41.md) 中 $M_0$ 是不同 $Q$ 中心的差次数和，那里取 $P=T^a$，现在 $Z=T^h$。每个差次数为 $h l_\zeta-a$，所以
$$
             M_0=h\sum_{\zeta\ne1} l_\zeta-a(n-1),\qquad
                       1-a+M_0=1+hk .
$$
故这里的 $k$ 正是 [G1347](../heights-20261222/bound41.md) 中的整数。其正性也可由首相位直接看出。设 $t_0=A/h$，则 $n=pt_0$，有 $(p-1)t_0$ 个 $l_\zeta=(p+q)t_0$，其余至少为一。于是
$$
                 k\ge (pq-p-q)t_0^2+t_0-1 .
$$
这重得 [G1366](../heights-20261222/square41.md)。
