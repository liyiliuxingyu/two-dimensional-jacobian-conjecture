# 一阶与二阶轮廓

## G652a　极阶还控制每项次数

固定 G651 的一个极点 $P$。省去下标，记 $c=c_P,\ \delta=qm-1,\ R=cr$，取 $\eta=V^{-1/R}$。可写
$$
 H=\beta+\sum_{i\ge1}\Gamma_i(s)\eta^i,\qquad
 \deg\Gamma_i\le\left\lfloor\frac{1+i\delta/c}{q}\right\rfloor ,
 \qquad \deg\Gamma_c=m .                                     \tag{652}
$$
零多项式的次数取负无穷。第一个非零项的下标是 $d_P$，特别 $d_P\le c$。$c=1$ 时必不分歧。不同的 $P$ 仍可能有同一个 $\beta$。在 $c=2$ 时允许 $\Gamma_1=0$，即二重分歧。

令 $d_w=qj+\ell$。同样有
$$
 Z=\sum_{i\ge0} Z_i(s)\eta^i,\qquad
       \deg Z_i\le
         \left\lfloor\frac{d_w/2+i\delta/c}{q}\right\rfloor . \tag{652a}
$$
事实上在 G651a 的开根参数上，$\tau^{d_w/2}Z$ 的平方全纯，因 $Z$ 是源多项式，进一步开二次根后它本身是全纯的。亦可从 Laurent 展开的平方排除负幂。$Z$ 在 $Y_s$ 上属于同一函数域，故代回 $u=s\tau^q$ 后只取 $\eta$ 的整数幂，且 $H$ 有限时 $Z$ 也有限。幂系数仍是 $s$ 多项式。特别若 $D(s,\beta)$ 不恒零，它必须是多项式的平方 $Z_0(s)^2$。

## G652b　最高次系数也可逐点检验

按 (650)，在开根参数为零时
$$
 (\tau^{d_w/2}Z)^2\big|_0
    =\kappa\,\mathcal H(u,0)^\ell
           (u-X_0\mathcal H(u,0)^q)^j .
$$
由于 $\mathcal H(u,0)$ 有 $m$ 重零，右侧零阶恰为 $m\ell+j$。故 $m\ell+j$ 为偶数。开根后首项的 $u$ 次数为 $(m\ell+j)/2$，相应的 $\tau$ 指数是
$$
             q(m\ell+j)/2-d_w/2=\ell\delta/2 .
$$
因此 $Z_{\ell c/2}$ 的次数恰为 $(m\ell+j)/2$。这里 (650)、(651a) 已保证 $\ell=1$ 时只有一个 $P$ 且 $c=2$。特别 $\ell=0$ 时 $j$ 为正偶数，$Z_0$ 的次数为 $j/2$，这在两个最高部因子相同的情形也成立。
