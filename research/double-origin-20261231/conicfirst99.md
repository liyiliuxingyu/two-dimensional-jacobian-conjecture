# 二次曲线模型在零平移与非零平移的差别

## G6545a　首一最小多项式

代 $w=\lambda+cX^{-a}$ 入 $D w^2-2w+u=0$，得
$$
            H_X(M)=M^{2a}+\frac{2c(D\lambda-1)}{J_0} M^a
                           +\frac{c^2D}{J_0},\qquad
                   J_0=D\lambda^2-2\lambda+u .
$$
$D,u$ 独立，$J_0\ne0$。由 G6544，次数等于 $[L:F]$，故的确是最小多项式。首个非常数系数下标为 $a$。当 $y=\infty$ 时 $D=z^2$ 极阶二，$u/D$ 剩余为 $-w^2$，故
$$
    \overline H_X(M)=
           M^{2a}+\frac{2c\lambda}{\lambda^2-w^2} M^a
                          +\frac{c^2}{\lambda^2-w^2}.
$$
其中 $w$ 是 $X$ 的非常数有理函数。

## G6545b　零平移强制一次

若 $\lambda=0$，则 $\overline H_X=M^{2a}-X^{2a}$，$j=a,\bar j=2a$。由 G6540，$R$ 必为一次。

若 $\lambda\ne0$，则 $j=\bar j=a$。这一相等仅与非一次的必要条件相容，还须排除一次。这里不将必要条件的逆向当作已证。下一章直接检查剩余方程的多条根。
