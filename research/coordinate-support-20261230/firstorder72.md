# 余数不同时取第一层修正

## G4443a　保留所有小于一的权

以下设 $u'\not\equiv u\bmod\pi$。置
$$
       B_u(T)=\sum_{\substack{0<t<P\\w_t<1}}r_t(u)T^t,\qquad
                     \lambda=\min(1,2\rho) .
$$
其中 $\rho$ 为 G4440 的最低正权。所有入选 $t$ 都满足 $J(t)=0$。故 G4437 同时处理这些余类，给出
$$
             0=H_u(Y)+B_u(T)K_u(Y)+O_1 .
$$
由 G4438，$K_u=H_u-YH'_u/c$。因 $B_u,H_u$ 都是 $O_\rho$，可得
$$
                 H_u=\frac{Y}{c}H'_u B_u+O_\lambda .
$$
同式适用于 $u'$。丢掉 $B_u H_u$ 时必须保留 $\lambda$ 的限制，不能在 $2\rho<1$ 时将它看成 $O_1$。

## G4443b　约化公因子的平方

取 $Q$ 为两个 $H$ 模 $\pi$ 的首一最大公因式的任意局部整数提升。由模 $\pi$ 的 Bézout 表达，$Q(Y)=O_\rho$。在剩余域写两者为 $\bar Q A,\bar Q B$。则交叉求导相减时 $\bar Q'$ 的两项消去，得到
$$
            H_u H'_{u'}-H_{u'} H'_u\equiv Q^2 C_1\pmod\pi
$$
对某个局部整数多项式 $C_1$ 成立。因此左边为 $O_\lambda$。这是对共同因子的平方使用次数，未要求两者的全部根在剩余域中分裂。
