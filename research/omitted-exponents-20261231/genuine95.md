# 重构的首面确实有不同根

## G6266a　排除可开成有理幂

若 $H_0^\nu$ 是有理函数，所有 $\nu\mu(P_0)$ 都为整数。由 G6265，$\bar R(X^y)$ 是有理函数的 $e$ 次幂。取根并将无穷值归一为一，所得有理函数与一的差在无穷仍有 $y\bar s$ 阶，而次数为 $y\deg\bar R/e$。由 G6258 的真分裂比例，次数严格小于 $y\bar s$，矛盾。

故 $H_0^\nu$ 非有理。由于 $\nu\deg H_0=1+y\bar s$ 是整数，$H_0$ 至少有两个不同根。若 $y=1$，G6264 已选一个有正重数的位置为零。若 $y>1$，零位置可以重数为零。

## G6266b　恢复有向整数

取
$$
       \bar j=n\bar z,\quad \bar f=y,\quad
       \bar W=be\bar z,\quad \bar J=\bar s\bar W,\quad
                      \bar M=be\,\bar U' .
$$
则 $\gcd(\bar j,\bar f)=1$ 且 $\bar j\bar M-\bar f\bar J=\bar W$。对每个正重数位置 $P_0$，恢复的后继整数为
$$
      \frac{\bar j\mu(P_0)-\bar W}{c(P_0)}
                         =-b\bar z\,q(P_0).
$$
因此其绝对值除以 $b$ 就是 G6258、G6261 的相应返回长度。若零坐标没有正重数，仍有辅助整数 $-\bar W/\bar f$。其余零重数位置只有 $q=e$，对应首面上额外的普通单零。
