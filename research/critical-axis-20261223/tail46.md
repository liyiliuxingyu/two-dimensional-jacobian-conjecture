# 未消去的半整数幂

## G1793a　两端必须有相同的最高项

继续 G1788，设 $c$ 奇。令
$$
       \delta=(S-1)/4,\qquad M=k(S-1),\qquad
       \mathcal L_P(D)=P'D-\frac4{S-1}PD' .
$$
在 $x=\infty$ 取首项为 $x^M$ 的 Laurent 展开 $P^\delta$，按非负幂和负幂记为 $[P^\delta]_++E_P$。两者都是偶级数，$E_P=O(x^{-2})$。因 $\mathcal L_P(P^\delta)=0$，有
$\deg\mathcal L_P([P^\delta]_+)\le4k-3$。先减去首项，再按 G1791b 比较次数，得
$$
        \phi_\varepsilon=\rho_\varepsilon[P_\varepsilon^\delta]_+
                   +\alpha x^2+\xi_\varepsilon
$$
且 $\alpha$ 同 G1792。由 [G1406](../heights-20261222/initial41.md)，第二目标在 $w^a$ 以前的系数也相同。故 G1791a 逆矩阵给出
$\deg\Delta\phi\le kS+1-a<M$，从而 $\rho_+=\rho_-=\rho$。比较 $x^{4k-1}$ 仍得 $\xi_+=\xi_-$。若 $\rho=0$ 则 G1792b 原样成立，故 $\rho\ne0$。

## G1793b　尾项的首个差异必须精确出现

记 $E_\pm=E_{P_\pm}$。由 (1789a)，
$\mathcal L_{\Delta P}(E_-)=O(x^{4k-a-3})$。因此在
$$
     \Delta B=\mathcal L_{\Delta P}(\alpha x^2+\xi_-)
               -\rho\{\mathcal L_{P_+}(\Delta E)
                                    +\mathcal L_{\Delta P}(E_-)\}
$$
中，$x^{4k+1-a}$ 处有非零余差 $(\alpha a-2)\gamma$。每个负幂 $x^i$ 在 $\mathcal L_{P_+}$ 下的首项乘数都是 $4k-4i/(S-1)>0$。故必有
$$
 \begin{gathered}
        \Delta E=d_*x^{2-a}+O(x^{-a}),\\
        (\alpha a-2)\gamma
             =-\rho\left(4k+\frac{4(a-2)}{S-1}\right)d_*\ne0 .
 \end{gathered}                                                   \tag{1793}
$$
这是对半整数幂尾项的必要条件。没有在多项式目标上实行分数次变换。
