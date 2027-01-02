# 主部的局部拼接公式

## G6630a　先取一个根的选择

设 G6629 的必要条件成立。在每个 $\alpha$ 取一条允许的 $D$。记 $b=f(\alpha),\ r=r_\alpha$。G6619 给 $D$ 的局部图
$$
             z=b+T^r,\qquad v=H_D(T)+T^{1-r}w .
$$
对原线约定 $r=1,H_D=0$。在 $\alpha$ 附近取 $T=T_\alpha(X)$ 满足 $T^r=f(X)-b$。因 $r$ 恰是零点重数，这里有 $r$ 个不同选择，均为 $X-\alpha$ 乘解析单位。记 $\operatorname{pp}_\alpha$ 为 Laurent 展开严格负幂的和。

## G6630b　只需取一个有限截断

指定 $R$ 在 $\alpha$ 的主部为
$$
              R_\alpha=\operatorname{pp}_\alpha
                          \big(f'(X) H_D(T_\alpha(X))\big).
$$
若 $D$ 为补轴，$H_D$ 的极阶为 $t_D>r$，故 $R_\alpha$ 的极阶恰 $t_D-r+1\ge2$。没有简单极项，因为
$$
                f'H_D(T_\alpha)\,dX
                            =r T_\alpha^{r-1}H_D(T_\alpha)\,dT_\alpha
$$
的每一项都有单值 Laurent 原函数。故这只需有限阶解析开根，亦可在 $\mathbb C[[X-\alpha]]$ 逐项进行。对原线所取主部为零。
