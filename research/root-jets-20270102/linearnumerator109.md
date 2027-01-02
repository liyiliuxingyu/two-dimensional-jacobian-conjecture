# 整数权三给出一个低次分子

## G7371a　这次消去的是核

$\mathcal L_3(h^3)=0$。若 $U_{k+1}$ 的次数为 $3R$，减去 $h^3$ 的相应倍数。因 $\deg a_{k+1}\le R+D$，剩余原像 $W$ 的次数至多 $D+1$，
$$
                a_{k+1}=\mathcal L_3(W),
                  \qquad \deg W\le D+1 .
$$
若次数原本不同于 $3R$，直接作同样的最高次比较即可。与 [G7370](lowexception109.md) 不同，这次右端完全没有修正项。$3R>D+1$，不会有两个不同的此类低次原像。

## G7371b　与前一项相除

令 $T=-3W/\alpha_{k+1}$，由 [G7368](adjacentvalues109.md) 得
$$
               \lambda_c^{k+1}=H(c)T(c).
$$
$H(c)$ 和 $\lambda_c$ 均非零，故 [G7370](lowexception109.md) 给
$$
               T(c)=\eta(c)\lambda_c,\qquad
               \deg T\le D+1,\quad \deg\eta\le1 .
$$
分母和分子的次数各减少 $R-1$。这不是说 $a_{k+1}$ 和 $a_k$ 本身有一个大公因子，只说明在所有指定根上，两个原像有同一个非零导数因子。用到的是原像低次部分的取值。
