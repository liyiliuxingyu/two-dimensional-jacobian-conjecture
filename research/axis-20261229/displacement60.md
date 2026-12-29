# 将两次位移放进同一个泛函

## G3397a　保留伸缩因子

由 [G3151](../projection-gap-20261228/traceshift57.md)，$C$ 不在 $N$ 的任一根处消失。[G3152](../projection-gap-20261228/companiongap57.md) 的第二式给出 $NT'-\sigma N'T=\kappa u^l C$，其中 $\kappa\ne0$，$T$ 是 $N^{1/3}$ 截到 $l$ 次。亦可把 G3394 的 $i=1$ 原函数写成 $N^{-1/3}$ 乘有理函数，由极点比较知该函数为次数至多 $l$ 的多项式，除以零点处的值即得 $T$。其零点处的值若为零，则至少有 $l+1$ 阶零，违反 $C\ne0$。

比较最后两项可得
$$
    \kappa C=-a+bu,\qquad
    a=(l+1)P_{l+1}^{-\sigma},\qquad b=(l-2\sigma)P_l^{-\sigma} .
$$
下面先假定 $b\ne0$，将在 G3401 单独证明。取 $h=a/b$，将 $C$ 乘 $\kappa/b$，$D$ 乘其平方，保持 (3395a) 及位移关系不变。于是 $C=u-h$。

## G3397b　第二阶的两个系数

置 $\delta=4(t^2-1)$ 及 $\delta D=d_0+d_1u$。[G3272](../contracted-lines-20261229/correctedmoment58.md) 给出
$$
 \begin{aligned}
 d_0&=-(h^2-2th+1)-\tfrac l2\big((4t^2-2)h^2-4th+2\big),\\
 d_1&=\tfrac l2\big(2t(h^2+1)-4h\big).
 \end{aligned}                                              \tag{3397}
$$
确实，两根 $\lambda_i$ 乘积一，和为 $2t$，在两根上的 $N'$ 互为相反数，平方同为 $\delta$。故 $A_1 A_2=-(h^2-2th+1)/\delta$。再将 $A_i^2=(\lambda_i-h)^2/\delta$ 代入两项和，使用 $R-1=l/2$ 即得。特别不能预先将 $d_1$ 设为零。
