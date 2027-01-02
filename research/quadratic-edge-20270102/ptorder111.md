# 由 q 在零点正则确定四个高次系数

## G7529a　平移后的两个 Laurent 多项式

由 [G7528](ptcoords111.md)，$z^2$ 的 $F$ 系数和 $z$ 的 $G$ 系数分别为
$$
                    M=3t^{-9} f Z+t^{-6}H,\qquad
                    U=-2t^{-6}g Z-t^{-3}K .
$$
要使它们关于 $q$ 为多项式，令所有严格正的 $t$ 次消失。因为 $\deg(fZ)\le10,\deg(gZ)\le7$，得到
$$
      \deg H\le7,\quad H_7=-3B f_8,\qquad
      \deg K\le4,\quad K_4=-2B g_5 .
$$
即使 $B=0$，这些最高系数的等式仍成立，这时实际次数可以降低。

## G7529b　读出 q 的常数项

另由 [G7507](startlinear111.md) 的 $M(0)=-b f_8,\ U(0)=b g_5$，得
$$
    H_6=(3d-b)f_8-3B f_7,\qquad
    K_3=(2d-b)g_5-2B g_4 .
$$
这里 $M,U$ 的常数项指 $q=0$，等价于 $t=\infty$ 处的常数项。$H_j,K_j$ 则指 $t^j$ 的系数。[形式文件](LayerConflict.lean) 的 $\mathrm{firstCoefficient}$ 和 $\mathrm{secondCoefficient}$ 核对两个线性式的代入。
