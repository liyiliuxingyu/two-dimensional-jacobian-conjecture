# 空缺到达边界时的非零项

## G1806a　最小共振恰在最后一层

若 $h=H_*$，则 (1805) 必须取到最高允许幂。具体分为
$$
 \begin{array}{c|c|c}
    &\text{首项}&\text{系数等式}\\\hline
 g>0& \Delta T\sim D_*Y^{1-b}&
    \gamma=-\rho(kq+(b-1)/\delta_h)D_*\\
 g=0& \Delta T\sim D_*Y^{2-b}&
    (\alpha b-i)\gamma=-\rho(kq+(b-2)/\delta_h)D_*
 \end{array}                                                   \tag{1806}
$$
在首行 $\psi=0$，在次行 $\mathcal L_{\Delta P}(\psi)$ 的首项乘数为 $q-\alpha b$。故直接由 G1805b 的差式及 (1798a) 得到。两行都强迫 $D_*\ne0$，后者用了 (1797a)。

## G1806b　不先假定共振到达边界

置 $A_\pm^*(t)=t^{2k}F_\pm(1/t)$，令 $m_h=\lfloor M_h/d\rfloor,\ f=\lfloor(h-g)/\tau\rfloor$。由于
$P_\pm^{\delta_h}=Y^{M_h}A_\pm^*(Y^{-d})^{\delta_h}$，(1805) 等价于
$$
       [t^j]\{(A_+^*)^{\delta_h}-(A_-^*)^{\delta_h}\}=0,\quad
       m_h<j\le\left\lfloor\frac{M_h+b-2-f}{d}\right\rfloor .
                                                               \tag{1806a}
$$
这里保留了严格不等号换成整数界时的一次损失。因 $b\ge Bd,\ f\le1,\ d>3$，至少有 $B-1=k$ 个连续系数同时为零。即使 $h<H_*$，这段空缺仍成立，无须猜测接着的系数非零。
