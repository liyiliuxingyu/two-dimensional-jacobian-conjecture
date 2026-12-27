# 同一项的微分方程表示

## G1190a　去掉唯一可能的高次部分

记 $\nu=c+1/u$，用 $\mathcal L_\nu(K)=FK'-\nu F'K$。由 [G909](../single-20261221/equations35.md)，$J_{u+2}=\mathcal L_\nu(K)$，$K$ 为多项式。若 $u\ge3$，先除去 G921 已排除的 $M=3$，则 $2h+1<M$。此时 $J_2=H^2$，因为二者次数小于 $M$ 且在全部底值相同。也有 $J_2=\mathcal L_{\nu-1}(K_*)$。由于 $J_2\ne0,\ \deg J_2<M-1$，$K_*$ 必有次数 $M(\nu-1)$，否则像的次数至少为 $M-1$。故
$$
            \mathcal L_\nu(F K_*)=F H^2,\qquad
                              \deg(F K_*)=M\nu .
$$
若 $u=2$，用 $\nu-2=c-1-1/u$，取 $\mathcal L_{\nu-2}(K_0)=1$，同理 $\deg(F^2K_0)=M\nu$，其像为 $F^2$。

## G1190b　低次部分的剩余自由度

由于 $\deg J_{u+2}\le M+2h$，$K$ 若有高于 $2h+1$ 的次数，只可能为 $M\nu$。减去上述相应多项式的常数倍，得次数至多 $2h+1$ 的 $K_{\rm low}$。在每个 $b$ 读值，
$$
     -\nu K_{\rm low}(b)=L(b)H(b)^2 .
$$
因此 $K_{\rm low}=-L H^2/\nu+F B_1$。当 $u\ge3$ 时 $B_1=0$；当 $u=2$ 时 $\deg B_1\le1$。所以对某些常数 $\xi_1,\xi_2$ 和至多一次的 $B_2$，有
$$
 J_{u+2}=F'LH^2-\frac{F}{\nu}(LH^2)'
          +\xi_1 FH^2+F F' B_2+\xi_2 F^2 .                  \tag{1190}
$$
$u\ge3$ 时 $B_2=\xi_2=0$。这里把 $\mathcal L_\nu(FB_1)$ 的两项都保留了。
