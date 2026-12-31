# 由嵌入性把全部根压到一个点

## G6003a　逐点检查整除的阶

取 $S$ 的一个根 $\beta$，重数为 $j$，令 $h_\beta$ 表示 $H$ 的零阶，为零或一。由 G6001，
$$
                  0\le\operatorname{ord}_\beta g=j+h_\beta-2 .
$$
在 G6002 的右侧提出 $g$，余因子为
$$
                E=\kappa-r^2D+2r(S/S')D' .
$$
此式在根处正则，$S/S'$ 首项为 $(t-\beta)/j$。故 $E$ 至少消失 $2-h_\beta$ 阶。特别对每个根都有 $D(\beta)=\kappa/r^2$。

由 $\mathbb C[R,S]=\mathbb C[t]$，又 $R=P(S)+D$，有 $\mathbb C[S,D]=\mathbb C[t]$。两个不同的根不能给相同的 $D$ 值。因此 $S$ 只有一个不同根，其重数为 $e$。

## G6003b　这个根必为 $\alpha$

若此根 $\beta\ne\alpha$，则须 $E'(\beta)=0$，即
$$
                     (-r^2+2r/e)D'(\beta)=0 .
$$
然而系数非零，且 $S'(\beta)=0$ 使 $D'(\beta)\ne0$。最后一步可将 $t$ 写成 $S,D$ 的多项式再求导。故 $\beta=\alpha$。

写 $\tau=t-\alpha$，有 $S=\sigma\tau^e,\ \sigma\ne0$。对任一原始 $e$ 次单位根 $\zeta$，$D(\alpha+\tau)-D(\alpha+\zeta\tau)$ 只能在零处消失，并在零处只有一阶零。因此此差为一次单项式，结合 $\deg D<e$ 得 $D$ 是一次式。
