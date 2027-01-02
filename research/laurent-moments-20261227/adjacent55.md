# 再固定相邻的整条边

## G2844a　只取等号项

令 G2835 的 $\lambda=a/b$，$a,b$ 为互素正整数，本节临时改用这两个字母表示斜率。置 $\kappa=[w^M]K$。抽取次数恰在界上的项，定义
$$
 \phi(Z)=\sum_{k\ge0}[w^{N+bk}]F_{ak}\, Z^k,\qquad
 \kappa\psi(Z)=\sum_{k\ge0}[w^{M+bk}]G_{ak}\, Z^k .
$$
两者常数均为一。若是有限 Laurent 对，则 $w=s^\lambda y$ 后的两个首式正是
$$
             A=y^N\phi(y^b),\qquad B=\kappa y^M\psi(y^b).
$$
对形式对只按 $y$ 的形式幂读这些式子，避免将无穷和当作 Laurent 多项式。

## G2844b　第二个边式已被确定

在 $\mathcal J$ 中逐次取 $[t^{ak}w^{R-1+bk}]$，只可能用等号项，因为所有贡献的次数增量都不超过层号除以 $\lambda$。由 $R\ge2$，右侧 $\chi$ 不贡献。于是
$$
         (P+\lambda N) A B'-(Q+\lambda M) A' B=0 .
$$
这里可逐项检验，把第 $ak$ 层中 $P-ak$ 视为 $P+\lambda N-\lambda(N+bk)$，多出的两个导数乘积相消。故
$$
                           \psi=\phi^{M/N}.                   \tag{2844}
$$
只需在幂级数中按常数一取根。真实的有限边要求这两个级数都是多项式。
