# 固定第一目标求导的准确系数

## G7846a　保持开根参数不动

记 $\mathcal G(Y,s)=G(X(Y,s),s)$。在 $Y$ 不变时，$F_X X_s+F_s=0$。在 $s$ 不变时 $F_X X_Y=3uY^{3u-1}$。将两式代入，得到
$$
 \begin{aligned}
       \partial_s\mathcal G
       &=\frac{F_XG_s-F_sG_X}{F_X}\\
       &=\frac{\lambda}{6u}Y^{1-3u}\partial_Y(X^2).
 \end{aligned}
$$
此处 $F_X$ 在 Laurent 系数域中可逆。与 [G3141](../projection-gap-20261228/firstaxisphase57.md) 的方法相同，将行列式保留到固定第一目标的求导之后，才在边界上取值。

## G7846b　所有指标共用的公式

由 [G7845](coefficientcut115.md) 中 $X$ 最高次为一，比较 $Y^{3v-j}$ 得
$$
       c_j'=\frac{\lambda(3S-j)}{6u}
                           [Y^{3S-j}]X^2 .
$$
例如 $j=3S-2$ 给 $\lambda\alpha^{-2}/(3u)$，$j=3S-1$ 给 $\lambda\alpha^{-1}x_0/(3u)$。再下一项导数为零，不能继续用相同系数解出 $X^2$ 的常数项。

该式是完整雅可比等式的逐系数结果。若只验证了低层的雅可比，需先说明可作完整形式延拓或给出截断余项的准确界。
