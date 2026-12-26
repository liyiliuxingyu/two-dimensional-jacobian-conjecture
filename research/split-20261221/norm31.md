# 用减去共同部分后的范数排除常根

## G671a　变化图的系数在碰撞处有极点

仍取 $\gamma_1\ne\gamma_2$。若 (667a) 有一个常根，交换标号使它为 $\gamma_1$。写
$$
       c^{h_0}=f(t),\qquad
       f(t)=a_0'+a_1'/(t-\gamma_2),\qquad a_1'\ne0 .
$$
于是 $t=\tau(z)=f^{-1}(z^{h_0})$ 与 $\gamma_1$ 是 (667a) 的两个不同有理根。在 $\mathbb C(z)((Y^{-1}))$ 中它们各给一个提升。分别记 $V_m,V_c$ 为对应值，$\chi$ 同 G669a，$J=1-N$。有
$$
                     V_m-\chi=Y^J d(z)+O(Y^{J-1}),\qquad
                   d(c(t))=v_J(t),\quad d\in\mathbb C(z).
                                                               \tag{671}
$$
因为代回 $z=c(t)+O(Y^{-1})$ 时首项不丢失，且 $t$ 是变化图上唯一的提升。按 G245a，
$$
           v_J=-R(t)/(N\lambda),\qquad
                   A_i'=\frac{a_{\gamma_i}}{B_t}-1
                              \ \ge\ \frac{b_i+1}{M_i}>0 .
$$
$R$ 在 $\gamma_i$ 是单零，故 $v_J$ 在 $\gamma_i$ 的有理极阶为 $A_i'$。更明确地，$v_J^N$ 是有理函数，极阶为 $N A_i'$。把它复合 $\tau$，得到 $d(z)^N$。方程 $z^{h_0}=f(\gamma_1)$ 的有限根按重数共有 $h_0$ 个，$\tau-\gamma_1$ 在它们处的零阶就是相应重数。因此 $d$ 在这组点的总极阶为 $h_0 A_1'$，允许全部合在零点。

## G671b　极点总阶过大

记 $L=\deg_Y(V_c-\chi)$。两式
$$
     (V_c-\chi)+(V_m-\chi),\qquad (V_c-\chi)(V_m-\chi)
$$
是关于 $z$ 的多项式系数 Laurent 级数。它们分别由 $-A/B-2\chi$ 及 $C/B+\chi A/B+\chi^2$ 得到，$B(\psi)$ 的 $Y$ 首系数为非零常数。因此必有 $L>J$。否则 $Y^{-J}(V_c-\chi)$ 与 $Y^{-J}(V_m-\chi)$ 的常数项都是某个首一二次式的根，系数在 $\mathbb C[z]$ 中。特别 $d\in\mathbb C(z)$ 整于 $\mathbb C[z]$，不能有有限极点。

设 $V_c-\chi$ 的首系数为 $Q(z)$。由和与积的最高项，$Q,Qd$ 都是多项式，且 $Q\ne0$。所以 $\deg Q\ge h_0 A_1'$。此时 $V_c-V_m$ 的首系数也为 $Q$，故 $\operatorname{in}_\psi\Delta$ 正比于 $Q^2$。由 (670a) 得
$$
      \frac{\mu}{B_t}\ \ge\ A_1'\ \ge\
                \frac{b_1+1}{M_1}\ >\ \frac{\mu}{B_t} .
$$
矛盾。这一步同时排除相同和不同最高部因子下的常根。

结合 G669b，**若两个最高部因子不同，两个底值必须相同**。若两个底值不同，则两个最高部因子相同，且 (667a) 两根均变。本结论未排除同一底值。
