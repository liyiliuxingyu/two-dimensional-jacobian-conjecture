# 同时缩小全部正末组

## G7150a　用直线上的剩余根计数

固定一条正中心轨道。设
$$
                 \rho'=\rho-\frac{Z}{rsN},
                 \qquad Y=\sigma^{Z/N}T .
$$
由 G7148、G7149，$P$ 在缩小后的自由圆盘上有界，剩余为 $N$ 次多项式 $P_*(T)$，由 $Zj=nN$ 的项组成，最高系数非零。一般 $\lambda$ 使 $P_*-\lambda$ 的 $N$ 个根非零且简单。逐根提升，得到该中心 $P=\lambda$ 的全部根，因为 [G7075](../paired-branches-20270101/saturated105.md) 已知恰有 $N$ 条。

它们任意两条的距离恰为 $\rho'$。于是 [G7078](../paired-branches-20270101/genusidentity105.md) 中原中心尺度下的有序根对损失为
$$
             \Lambda_O=rN(N-1)(\rho-\rho')=(N-1)Z/s .
$$
即使 $P_*$ 还有其他低项，简单剩余根仍给这个等式。

## G7150b　计算实际点数

固定原中心后有
$$
                 r\rho'=r+\frac{bZ}{N},\qquad
                    \operatorname{den}(r\rho')=N/f .
$$
因 $b$ 与 $N$ 互素。新首系数非零，保持它的惯性长度至少 $N/f$，而简单提升的唯一性说明长度不必更大。原底上每个点次数 $rN/f$，全轨道给 $f$ 个点。这里中心截断在 $\rho$ 与 $\rho'$ 之间没有新项，因为根从 $Y=\sigma^{Z/N}T$ 开始。

故 $a_{P,O}=f$。这个点数由 $\gcd(N,Z)$ 决定，不是旧尺度分母 $s$ 或质量 $N$ 本身。
