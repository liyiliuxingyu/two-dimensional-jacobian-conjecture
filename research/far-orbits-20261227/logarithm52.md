# 先按底曲线展开再取对数留数

## G2347a　两个变量的次序

取底曲线上一点和局部参数 $\pi$，系数嵌入 $\mathbb C((\pi))$。若 $U\in\mathbb C[[\pi]][z]$，其模 $\pi$ 约化 $U_0$ 非零，则在 $\mathbb C(z)[[\pi]]\,dz$ 中有
$$
    \frac{U'}U dz=\frac{U_0'}{U_0}dz+
       d_z\sum_{j\ge1}\frac{(-1)^{j-1}}{j}
                                 \left(\frac{U-U_0}{U_0}\right)^j .
$$
每一 $\pi$ 阶只用有限项。因此在任何固定的有限 $z=\xi$ 处逐系数取留数，所得级数恰是常数 $\operatorname{ord}_{\xi}U_0$。理由是有理函数的导数在每一点留数为零。这一结论允许多个根在约化时相撞。

## G2347b　假定有系数极点

先设 $t$ 在该点有限，记 $t_0=t\bmod\pi$。取最小的非负整数 $e,f$ 使
$$
             U=\pi^e A,\quad V=\pi^f B
$$
的全部系数整。因常数项归一，约化均非零。若 $e+f>0$，则 $U_0 V_0$ 在零和一都为零。确实 $A(1)=\gamma,\ B(1)=\delta$ 固定，凡乘了 $\pi$ 正次者在两点都约化为零。写
$$
     j=\operatorname{ord}_0 U_0,\qquad l=\operatorname{ord}_0 V_0.
$$
于是 $1\le j+l\le K-1$。令 $C_*=\pi^{e+f}C$，由
$$
                   U'V-tUV'=C_* z^{K-1}
$$
知 $C_*$ 整。比较约化后的 $z^{j+l-1}$ 项，得到 $j=t_0 l$。特别 $l>0$，这里不要求 $t_0\ne0$。
