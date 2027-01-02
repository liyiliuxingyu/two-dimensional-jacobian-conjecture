# 固定图线和一元有理函数

## G6778a　原平面的整条不可约分量

在 G6775 的矩形中令 $\beta=P/D$ 为既约式，$t=y-\beta(x)$。写
$$
             U=H(x)+\sum_{i>0} U_i(x)t^i,\qquad
             V=\sum_{j>0} V_j(x)t^j .
$$
非零项满足 $e\mid i,\ j\equiv1\bmod e$。由面积 $H'V_1=1$。特别 $H$ 非常数。此外 $F=Dy-P$ 整除 $V$，由本原一次多项式的 Gauss 引理得出。在仿射曲线 $F=0$ 上，
$$
                        (V/F)|_{F=0}=1/(D H').
$$
这是可逆正则函数，因 $D$ 和 $H'$ 在该穿孔直线上均无零极。目标剪切若按 G6775 进行，$H$ 也不改变，因为 $V=0$。

## G6778b　只需考察有限多个位置

令 $S$ 为 $\beta$ 的全部有限极点再加无穷点。$H$ 及 $V_1$ 的有限极点仅可能在 $S$ 内，所以 $H'$ 的全部零极在 $S$ 内。对 $c\in S$，有限时取 $s=x-c,\ \lambda=1$，无穷时取 $s=1/x,\ \lambda=-1$，则 $dx/ds=\lambda s^{\lambda-1}$。若 $H$ 在此有限，取 $h_c=H(c)$，否则置 $h_c=0$。记
$$
           d_c=\operatorname{ord}_s(H-h_c)\ne0 .
$$
于是 $\operatorname{ord}_s H'=d_c-\lambda$，$\operatorname{ord}_s V_1=\lambda-d_c$。对全部位置求和得 $\sum_{c\in S} d_c=|S|-2$。这是有符号的等式，极点处取负值。
