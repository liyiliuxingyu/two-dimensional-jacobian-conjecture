# 非整数次幂的尾项要再满足一段空缺

## G1805a　首个共振的标准式

取 G1804 的最小 $h$。记 $\delta_h=(S-h)/q,\ M_h=k(S-h)$，令 $\rho\ne0$ 为两个 $\phi$ 的共同首系数。在 $Y=\infty$ 定义
$$
      P_\pm^{\delta_h}=[P_\pm^{\delta_h}]_++T_\pm,\qquad
        \mathcal L_P(f)=P'f-\delta_h^{-1}P f'.
$$
记 $\Delta T=T_+-T_-$，此处 $T_\pm$ 是严格负幂部分。因 $\mathcal L_P(P^{\delta_h})=0$，其多项式部分经算子后次数至多 $kq-2$。又所有幂均同余于 $M_h$。按 G1802b，
$$
 A_{\pm,h}=\mathcal L_{P_\pm}(\psi_\pm)-
                              \rho\mathcal L_{P_\pm}(T_\pm)
$$
其中 $\psi$ 只在 $h=t_*$ 可为常数，在 $h=\tau$ 为 G1804a 的 $\alpha Y^2$，其他层均为零。常数情形比较 $Y^{kq-1}$，由 $\deg\Delta A_h\le kq-b+1$ 得两常数相等。以下都记 $\psi$。

## G1805b　先给出统一界

从上式相减，
$$
  \rho\mathcal L_{P_+}(\Delta T)
      =\mathcal L_{\Delta P}(\psi)-\Delta A_h
                            -\rho\mathcal L_{\Delta P}(T_-) .
$$
最右项次数至多 $kq-b_0-2$。对任何负幂 $Y^j$，$\mathcal L_{P_+}$ 的首乘子是 $kq-j/\delta_h>0$，次数升 $kq-1$。于是
$$
     \Delta T=O(Y^{1-b+\lfloor(h-g)/\tau\rfloor}).
                                                               \tag{1805}
$$
确实当 $h<g$ 时 $h<t_*$，故 $\psi=0$。其余情形中用 $b_0\ge b$ 和 $\psi$ 的两种次数即可。
