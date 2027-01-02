# 第一条分裂必须包含整个纵次

## G7255a　最高的非零中心幂次

固定高重根。由 [G7228](../balanced-disks-20270101/firstcluster107.md)，各非原线中心最高幂次 $d_j=\nu(b_j)>0$。正末组非空，且其中心最高幂次严格大于 $\rho_j>1$。令
$$
                           d=\max_{j\ne0}d_j>1 .
$$
以截断零和尺度 $d$ 取盘。原线给剩余零，至少一个其他中心给非零剩余，且全部组的尺度都小于 $d$。所以适用 G7251 至 G7254，参数为 $D=n,\ r=1,\ E=nd-\alpha,\ J=\alpha-n$。

## G7255b　首边整除增强原线次数界

原线归一质量为 $b$。高度式给
$$
               E=bd+\sum_{j\ne0}N_j(d-d_j)\ge bd .
$$
因此 $\ell=n(d-1)/E<n/b$。从 $n\mid\ell(\alpha-n)$ 得 $n/\gamma\mid\ell$，其中 $\gamma=\gcd(n,\alpha)$。结合严格上界，
$$
           \boxed{\quad \gamma>b,\qquad
                         \gcd(B,A_c)>B_c .\quad}
$$
每个高重根分别满足。该证明不要求首个非零根方向本身通向正末组，只须最高幂次大于一。在原单位下同一估计也能由 [G251](../rulings-20261219/edges18.md) 的首边及 [G255](../rulings-20261219/link18.md) 的常系数约束导出。
