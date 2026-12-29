# 极点不能靠更改积分常数消除

## G2695a　每个零点都是极点的方向

固定任意 $X\ne0$，取 G2693 中 $P$ 的 $b$ 重根 $\alpha$。若 $H(Q(\alpha))\ne0$，则 $V$ 有 $(t+k)b$ 阶极点。若 $H(Q(\alpha))=0$，由 $(H(Q))'=cP^k$，分子有 $kb+1$ 阶零点，仍有 $tb-1>0$ 阶极点。故包含零高度方向在内，全部方向都不正则。

## G2695b　准许任意有理积分常数

保留 $U=T^t,\ T=P(z)/X,\ z=Z/X^k$，只要求 $V$ 有理且外积为 $\gamma\,d\log X\wedge dZ$。在有理函数域中 $T,z$ 是坐标，因为 $X=P(z)/T$。从
$$
  d\log X\wedge dZ=-X^k\,d\log T\wedge dz
$$
推出
$$
     V=B(T)-\frac{\gamma}{t}T^{-t-k}\int_0^z P(v)^k\,dv ,
                         \qquad B\in\mathbb C(T).             \tag{2695}
$$
有理函数对 $z$ 求导为零的常数域为 $\mathbb C(T)$。特别对 G2693，积分项可写为 $T^{-t-k}H(Q)$，余下常数并入 $B$。每个 $\zeta\in\mu_t$ 都有 $Q$ 的原像，此处的 $P$ 为零，且 $H(\zeta)=\zeta H(1)$ 互不相同。若所有这些方向上 $V$ 都正则，则 $T^{t+k}B(T)$ 在零处有极限，须同时为所有 $-H(\zeta)$，矛盾。
