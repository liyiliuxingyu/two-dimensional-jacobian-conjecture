# 第一项变化与两张图的选择

## G667a　在 U 固定的根上截断 H

在一般 $t$ 纤维用 $Y^N=U$ 反解 $y$，使 $Y\sim\lambda y$，$\lambda\propto P(t)^{1/B_t}$，其中 $P$ 同 G660c。写
$$
       H=\phi(Y)+c(t)Y^I+\cdots,\qquad
             \phi(Y)=\sum_{k>I}\phi_kY^k,\qquad c'(t)\ne0 .    \tag{667}
$$
$\phi_k$ 是常数，$\deg\phi=B_t$，$I<B_t$。第一项变化一定存在，因为 $H$ 与 $U$ 代数无关。令
$$
              h_0=\gcd(N,\{k:\phi_k\ne0\}),\qquad
              d=\gcd(h_0,I).
$$
于是 $h_0\mid B_t$。以 $Y/\lambda$ 为首一变量反解，知 $\phi_k\lambda^k,c(t)\lambda^I$ 在 $\mathbb C(t)$ 中，故 $\lambda^{h_0}$ 及 $c^{h_0/d}$ 也在其中。$N$ 次旋转给 $N/h_0$ 个不同的 $\phi$，每组 $h_0$ 个根。这些都是 $\mathcal L(t,Y^N,w)$ 关于 $w$ 的根，因为 $F=\mathbb C(t,U,H)$。

## G667b　最高阶的二次式

作代换 $w=\phi(Y)+zY^I$，$z$ 独立。在 $Y$ 的最高幂处，由 (666) 和根的乘积知 $\mathcal L$ 的系数正比于
$$
                   A_0(t)\big(z^{h_0/d}-c^{h_0/d}\big)^d .
$$
其他组贡献的常数都非零且不依赖 $t$。左边每个 $z$ 系数都是次数至多二的 $t$ 多项式。于是 $c^{h_0/d}$ 在 $t=\infty$ 有界，非恒定故有有限极点。$A_0$ 的根全单，取常数项即迫使 $d=1$。最高式成为
$$
                     A_0(t)z^{h_0}-C_0(t),\qquad
     C_0=A_0 c^{h_0}\in\mathbb C[t],\qquad\deg C_0\le2 .       \tag{667a}
$$
$C_0$ 至少在一个 $\gamma_i$ 非零。如果在两个都非零，(667a) 在 $\mathbb C(z)$ 上是关于 $t$ 的不可约二次式。先在 $\mathbb C(t)$ 上看 $z^{h_0}-C_0/A_0$，取倒数变量，在一个单极点用 Eisenstein 判据得不可约，再用两系数互素及 Gauss 引理。若只在一个非零，去掉常数根后是一次式。下文称前者为两根均变，后者为有一个常根。这里只说最高式的根。
