# 最低许可高度上的归一参数

## G7084a　先核对最高项是否存在

设 G7060 的 $g_0$ 已知。如果高度 $t=1/g_0$ 满足 $\epsilon(t)=1$，则由 G7076，任一此高度的满纵次元素 $P$ 有几何整的一般纤维。G7061 的 $\Delta=0$ 充分保证这一存在性，但本章先不要求等号。

对每个正轨道 $O$，写
$$
       N=d/g_0,\qquad Z=z/g_0,\qquad
             b=(Sd-1)/s,\qquad \lambda_*=r\rho .
$$
$N,Z$ 都是正整数，$(b,d)=1$。因 $\lambda_*=r+Sz/s$，
$$
        A_*=N\lambda_*-Z/s=Nr+bZ\in\mathbb Z,
          \qquad (N,A_*)=\gcd(N,Z) .
$$
这里 $A_*$ 是局部直线的终点高度，不是矩形长边。

## G7084b　分歧差在亏格式中的位置

以 $g_P$ 记 $P$ 的几何一般纤维亏格。把 $H=J+G_*-2g_0+2\Delta$ 代入 G7078。由 $J=SL-\sum_O z/s,\ L=\sum_O d z/s$，得
$$
 \begin{aligned}
     2g_P={}&\frac{2\Delta}{g_0}+
       \sum_O\left((N-1)Z/s+\gcd(N,Z)
                                  -a_{P,O}-\Lambda_O\right).
 \end{aligned}
$$
这里各 $N,Z,r,s$ 均随轨道取值。最低许可高度若没有全局最高项，不可直接在右端代数值后要求其非负。
