# 两个截断相同与不同

## G680a　相同时只余一个额外极点且不分歧

仍设 $ed=2$。若 G679 的两份 $\chi(\epsilon Y)$ 相同，则 (669) 成立。因此 $b_1\ne b_2$ 不可能，因为 G669b 只需对取到较小 $b$ 的因子使用 (678a) 的下界。若 $\ell=0$，G672a 的次数比较也仍成立，得 $\beta_1=\beta_2$，已由 G679b 排除。

故只余 $\ell=1$ 的一个额外极点，且 $d_P=1$。取 G654 的常数 $P_0$。若 $P_0\ne0$，由 (654b) 得
$$
 [u^{2b}]\Delta\ \propto\
          \big((z+P_0)^{2r}-(z-P_0)^{2r}\big)^2,\qquad
                              z^2=L(w).
$$
这里 $z$ 只在本式中指开根变量。因为 $B(w)\propto(w-\beta)^{2r}$，且 $L(w)-P_0^2$ 正比于 $w-\beta$，分母已经约去。右边 $w$ 次数是 $2r-1$。于是 $\Delta$ 权次数至少 $2qb+2r-1$，中心根数至多 $2b$，后项用 $\deg_u\Delta=2b$。如 G672a 得
$$
  1-qB_t\ge (qb-r-1/2)B_t-b(qB_t-A_*)\ge -B_t/2 ,
$$
矛盾。所以 $P_0=0,\ \beta=\beta_0$。由 (652) 及 (654)，此时 $0\ne\Gamma_1$ 的次数严格小于 $m/2$。这不排除 $\Gamma_1$ 是非零常数。

## G680b　不同时必须保留偶数旋转

若两个截断不同，则在 $\psi$ 上 $V-V^\iota$ 的首项次数严格大于 $1-N$，系数是非零常数。故 $\operatorname{in}_\psi\Delta$ 及 $\operatorname{in}_\psi D$ 均为非零常数。

记 $h_\lambda$ 为使 $\lambda^{h_\lambda}\in\mathbb C(t)$ 的最小正整数。由 G245a 及 G667a，
$$
              h_\lambda\mid h_0,\qquad
                         \chi\in\mathbb C[Y^{h_\lambda},Y^{-h_\lambda}].
$$
由 (678c)，$h_0\mid 2 h_\lambda$。因截断不同，必有 $h_0=2h_\lambda$。两种情况还能细分。

- 若 $(d,e)=(1,2)$，则 $f$ 作为 $x$ 的二次多项式必是平方。因为 $c\lambda^I$ 有理，所以 $c^{h_\lambda}$ 有理，$f=c^{2h_\lambda}$ 是有理函数的平方。
- 若 $(d,e)=(2,1)$，两个旋转之比为 $-1$。故 $h_\lambda$ 必为奇数，否则 $\chi$ 仍相同。

特别 $h_0$ 奇数时不会发生本节的不同截断。这里没有把两份 $V$ 各自的常系数段误当成同一个段。
