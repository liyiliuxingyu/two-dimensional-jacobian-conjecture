# 分裂时由两条轴消去全部负次项

## G1453a　先消去一个方向

在 (1451a) 取
$$
       T=X^4Y-\kappa_2 X^2-bX-\gamma,\qquad
       Y=\kappa_2 Z^2+bZ^3+(T+\gamma)Z^4 .
$$
于是 $V=T+b/Z+\kappa_2/Z^2$。第一条轴上 $T=v-\gamma$，故目标是 $Z,T$ 的多项式。按 (1450) 与 (1450a)，$Z^j T^i$ 满足 $j\le4r,\ 2j-i\le r$，第一界的最高系数为 $c_r(T+\gamma)^r T^{7r}$。因为每把一个 $T$ 换成 $1/Z$ 或 $1/Z^2$，两种权同时严格下降。

## G1453b　再看第二条轴

令
$$
                  T=1/s,\quad Z=s(\Delta+w s).
$$
当 $s\to0$ 时，$T-\Delta/Z=w/(\Delta+w s)$ 正则。因此由第二条轴，目标没有 $s$ 的负幂。两式的 $s$ 次数上界分别为三、二，仍有 (1452)。同时
$$
     dX\wedge dY=-Z^2dZ\wedge dT,\qquad
       P_s Q_w-P_w Q_s=\lambda s^2(\Delta+w s)^2,\quad
                              \lambda\ne0 .                   \tag{1453}
$$
$w$ 次数至多为 $4r$。在 $j=4r$ 取 $i=7r$，给 $s^r w^{4r}$ 的非零项，故 $\deg d_3=12,\deg G=8$。对 $s^r$ 的贡献要求 $j\ge r/2$ 且达到 $2j-i=r$，故有 $w^2\mid d_3,\ w\mid G$。写
$$
           d_3=w^2d(w),\qquad G=wH(w),\qquad
                         \deg d=10,\quad\deg H=7 .             \tag{1453a}
$$
