# 两种分裂共用一个三次表示

## G1389a　第一张图给出的矩形

取 G1387b 的第二或第三种。置
$$
      Z=1/X,\qquad T=X^3Y-\kappa X-\gamma,
                   \qquad Y=\kappa Z^2+Z^3(T+\gamma).
$$
指数二的第一张图说明 $P,Q$ 属于 $\mathbb C[Z,T]$。按原来 $(3,1)$ 边的权，有 $\deg_Z P\le9,\deg_Z Q\le6$，其最高系数分别为
$$
           c_P (T+\gamma)^3 T^{24},\qquad
           c_Q (T+\gamma)^2 T^{16},\qquad c_P c_Q\ne0 .
$$
此外由 (1385)，单项式 $Z^jT^i$ 分别满足 $3j-i\le3,2$。因为此处只从 $X^3Y-\gamma$ 减去 $\kappa/Z$，严格晚于 $Z^{-1/3}$，权的极值不变。

## G1389b　第二张图消除负幂

取 $s=1/T$，并设
$$
         Z=s(\Delta+\beta s+w s^2),\qquad
                  w=T^3 Z-\Delta T^2-\beta T .
                                                               \tag{1389}
$$
在第二种图上 $T=\Delta/Z+(c-\gamma)+Zv$，故取 $\beta=\Delta(c-\gamma)$。固定 $w$，代 (1389) 得 $T-\Delta/Z-(c-\gamma)=O(s)$，所以 $v$ 有界。在第三种图上 $T=c/t+v-\gamma$，取 $\Delta=0,\ \beta=c^2$。此时 $Z=s^2(c^2+ws)$，可以取 $t=cs(1+O(s))$，也有 $v$ 有界。故两种情形中 $s=0$ 都不产生负幂。

每个 $Z^j T^i$ 变为 $s$ 次数至多 $3j-i$ 的 Laurent 多项式。因此两式成为
$$
     P=d_3 s^3+d_2 s^2+d_1 s+d_0,\qquad Q=G s^2+F s+E .
$$
各个 $d_i$ 的 $w$ 次数至多九，$G,F,E$ 的次数至多六。最高次项由 $Z^9,Z^6$ 的首式给出，故 $\deg d_3=9,\deg G=6$。
