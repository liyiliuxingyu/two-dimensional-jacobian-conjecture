# 约化固定方程强迫出现整条坐标轴

## G4570a　系数的倒数关系

记 $n=\deg h,\ l=\operatorname{ord}_0 h$。由 G4569，
$$
    A'/A=-H(z')h(z)/(vh(z')),\qquad
    \mathcal J=C_{17} z^{rt-2}v^{r-2}
                                (h(z')/h(z))^{r-1} .
$$
因此 $h(\lambda/z)/h(z)$ 是单项式。取零端的阶得
$$
                  e_g=rt-2-(r-1)(n+l)>0 .
$$
故 $t\ge1$。由 $f$ 在 $g=0$ 上为单位得 $h(0)\ne0$，即 $l=0$。所以 $A'/A$ 为非零常数乘 $z^{n-t}/v$。

## G4570b　固定因子的选择

记 $\mathcal F=\Omega/\eta$，按 [G4012](../conjugate-axis-20261230/fixedfactor67.md) 取约化的平面固定方程。由于 $z'=\lambda/z$，每个固定分量都在 $z=\zeta,\ \zeta^2=\lambda$ 上。除 $p_0$ 外各水平不可约，$z=p_0$ 由 $A=0$ 及可能的另一条约化曲线组成，后一条是从 $z-p_0$ 中除尽 $A$ 的幂所得。因而
$$
                 \mathcal F=C_{18} A^j\prod_{\zeta\in I}(z-\zeta),
                           \qquad j\le1 .
$$
允许 $j<0$。拉回比在 $v$ 上的幂为 $-j$，由于 $\mathcal F'\mathcal J=\mathcal F$，有 $j=e_f=r-2>0$。故 $r=3,\ e_f=1,\ j=1$。$A=0$ 被逐点固定，且 $I$ 不含 $p_0$，否则 $A$ 会出现至少二次。
