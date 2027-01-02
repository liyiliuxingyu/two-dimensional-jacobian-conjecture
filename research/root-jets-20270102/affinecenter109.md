# 旋转中心不能落在根上

## G7331a　先看最高项的特征

令 $\varepsilon$ 在 $h(0)=0$ 时取一，否则取零。其余根均成完整 $d$ 元轨道，故 $R\equiv\varepsilon\bmod d$，$h(\zeta x)=\zeta^\varepsilon h(x)$。令 $P_b=[h^b]_{\ge0}$，在无穷取首一形式根。若 $bR$ 是正整数，$P_b$ 的全部幂次与 $bR$ 模 $d$ 同余。因而 $\mathcal L_b(P_b)$ 的全部幂次与 $bR+\varepsilon-1$ 同余。

用 G7330 在 $j=0$ 的非零常数。由 [G7318](../local-quotients-20270102/primitivedegree108.md)，$U_0$ 为 $P_{b_0}$ 的常数倍，故
$$
                    2R-D+\varepsilon-1\equiv0\pmod d,
              \qquad D\equiv3\varepsilon-1\pmod d .
$$

## G7331b　利用二次幂和

若 $\varepsilon=1$，则 $D\equiv2\bmod d$，特别 $D\ne1$。由 $k\ge3$，$2D<R-1$。用 G7330 在 $j=2$ 的式子及 [G7318](../local-quotients-20270102/primitivedegree108.md)，$a_2$ 只能具有幂次余类 $2R+D+\varepsilon-1\equiv2D\bmod d$。而 $2m a_2=p_2$ 在根零处等于 $v(\mu+\mu^2)\lambda_0^2\ne0$，故 $d\mid 2D$。由 $R=kD\equiv1\bmod d$ 得 $d\mid2$，于是 $d=2$ 且 $D$ 偶，再与 $R\equiv1\bmod d$ 矛盾。

故必有 $\varepsilon=0$，从而 $d\mid D+1,\ d\mid k$。以下 $h$ 在旋转下恒等。
