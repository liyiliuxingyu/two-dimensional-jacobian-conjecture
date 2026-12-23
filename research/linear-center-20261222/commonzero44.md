# 最高外积有一个单零

## G1631a　另一个不限次数的命题

设 $p\ge3$ 为奇数，$N\ge4$，在 $\mathbb C[s,w]$ 取
$$
 \begin{aligned}
 P&=s^pD(w)+\cdots,\qquad Q=s^2H(w)+sF(w)+E(w),\\
 \deg D&=pN,\qquad \deg H=2N,\qquad D,H\text{ 首一且均在零消失},\\
 [s^{p+1}][P,Q]_{s,w}&=\lambda w,\qquad
 [s^{p+1-i}][P,Q]_{s,w}=\lambda e_i\quad(1\le i\le3),
 \qquad \lambda\in\mathbb C^*,\ e_i\in\mathbb C .
 \end{aligned}                                                \tag{1631}
$$
若
$$
 F(0)=e_1 H'(0),\qquad \deg F=2N,\qquad
                       E-F^2/(4H)=O(1)\quad(w\to\infty),       \tag{1631a}
$$
则这样的 $P,Q$ 不存在。证明与 G1605 有两点差异。变形允许零点极点，无穷次数的增长也不同。以下不使用任何矩形输入。

由 $pDH'-2D'H=\lambda w$，两者在零仅有单根，$H$ 处处无重根。令 $a=-[w^{2N}]F/2\ne0$。先换 $s=a s'$ 并除去 $a^p,a^2$。这把 $a$ 归为一，将 $e_i$ 变为 $e_i/a^i$，所有条件保留。再令 $s'=T+1$。重新用 $F,E$ 表示此时的系数，则 $\deg F<2N$，平方完成的余式不变，且
$$
 [P,Q]_{T,w}=\lambda\{w(T+1)^{p+1}
        +e_1(T+1)^p+e_2(T+1)^{p-1}+e_3(T+1)^{p-2}\}
        +O_T(p-3).
$$
此处及以下 $O_T(k)$ 表示 $T$ 次数至多 $k$。$F(0)=e_1 H'(0)$ 仍成立。
