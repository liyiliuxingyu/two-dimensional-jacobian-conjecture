# 在分圆域中比较取幂与域自同构

## G2358a　两个首一多项式

令 $P$ 为 $c$ 在 $E$ 上的首一极小多项式，次数 $d_*$，根为 $c_i$。取 G2357 的 $\ell$，在 $E$ 上用 $\sigma(\zeta_m)=\zeta_m^\ell$。考虑
$$
                 P_\ell(Z)=\prod_i(Z-c_i^\ell),\qquad P^\sigma(Z).
$$
两式系数均属于 $\mathcal O_E[1/B]$，因 $Bc_i$ 是代数整数。且
$$
               P^\sigma\equiv P_\ell
                       \pmod{\ell\,\mathcal O_E[1/B]} .       \tag{2358}
$$
确实 $P_\ell$ 各系数模 $\ell$ 等于原系数的 $\ell$ 次幂。对 $s\in\mathcal O_E[1/B]$，$\sigma(s)\equiv s^\ell$，可按下述方式核对。

## G2358b　不假设任意代数整数的幂基

取 $\zeta_m$ 的幂基，记其迹判别式为 $\Delta$。模 $\ell$ 时 $Z^m-1$ 无重根，因此第 $m$ 个分圆多项式无重根，$\ell\nmid\Delta$。对任一 $s_0\in\mathcal O_E$，用各个基元素乘 $s_0$ 再取迹，得到整数。解迹矩阵方程可将 $\Delta s_0$ 写成 $\zeta_m$ 的整数多项式。于是 $\sigma(\Delta s_0)\equiv(\Delta s_0)^\ell$。消去与 $\ell$ 互素的 $\Delta$ 及 $B$ 的幂即得所需。

初等对称函数取幂的同余也可先在含全部根的整环中计算。若差除以 $\ell$ 后整于 $\mathbb Z[1/B]$ 且属于 $E$，它就在 $\mathcal O_E[1/B]$，所以没有将模素理想的同余擅自提升为模 $\ell$。
