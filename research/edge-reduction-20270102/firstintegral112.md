# 原因子在退化时只能共用一个底式

## G7578a　从幂相等提取共同多项式

现反设 $\bar\gamma=0$。由 [G7577](primitivegamma112.md)，$\bar D^u=\bar A^v$。两式均首一，且 $\gcd(u,v)=1$。对每个不可约因子，$\bar A$ 的重数必是 $u$ 的倍数，$\bar D$ 的重数必是 $v$ 的倍数，除后相同。因此有首一 $H\in K[p]$，
$$
                      \bar A=H^u,\qquad\bar D=H^v,\qquad \deg H=e .
$$
由于 $\bar A(0)=0$，有 $H(0)=0$。若零是 $H$ 的唯一根，[G7574](valuation112.md) 给 $H=p^e$，则 $\bar A,\bar D$ 均为单项式，与 [G7575](scaleunit112.md) 保留的非首单位系数矛盾。因此 $H$ 至少有两个不同根。

## G7578b　保留差项的微分

写 $W=\bar U$，代入 $\overline{\mathcal L}(W)=p^b\bar D^{u-1}$，得
$$
       H^u W'-uv H^{u-1}H' W=p^b H^{v(u-1)} .
$$
因 $H\ne0$，可在多项式环中约消 $H^{u-1}$。由 $\eta=(u-1)(v-1)$，
$$
                    H W'-m H'W=p^b H^\eta,\qquad m=uv .
$$
此外 $0\ne W$ 且 $\deg W\le e(\eta-1)+b+1$。这里允许约化降低次数。
