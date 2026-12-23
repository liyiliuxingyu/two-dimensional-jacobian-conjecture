# 前两条奇矩等式已经强迫分母为一

## G1889a　计算到第二项

设 $r_0>0,\ \eta\ne1$。使用 [G1682](../odd-moments-20261222/strict45.md) 的 $\mu_i$ 及奇矩等式，$a_i$ 与 G1888 相同。取 $u=2/c$，由前两行得到
$$
 \begin{aligned}
 a_1&=(2-1/c)\mu_1/6,\\
 -a_2&=\frac{u-2}2a_1^2+\frac{(u-2)(u-3)}6\mu_1 a_1
          +\frac{(u-2)(u-3)(u-4)}{120}\mu_2 .
 \end{aligned}                                                 \tag{1889}
$$
令 $\eta=e^{2\mathrm i\theta},\ x=\cot^2\theta,\ b=4\eta\sin^2\theta$。由 [G1413](../heights-20261222/realshift41.md) 有
$$
 \frac{\mu_1}b=\frac{2c+3x-1}{2c},\qquad
 \frac{\mu_2}{b^2}=\frac{4c^2+20cx+15x^2-10x-1}{4c(c+1)} .
$$
代入得
$$
 \begin{aligned}
 a_2/b^2&=\frac{(c-1)(2c-1)}{720c^5(c+1)}N_c(x),\\
 N_c(x)&=45(c-1)(2c-3)x^2+30(c-1)(2c-3)(2c-1)x\\
        &\qquad-8c^4+12c^3+42c^2-53c+15 .
 \end{aligned}
$$

## G1889b　所有共轭必须同时为零

$N_c$ 在正半轴严格递增。若 $\eta$ 的奇数阶 $h\ge5$，原式在 $\eta$ 处为零会导致在其共轭 $\eta^2$ 处也为零。但对应的 $x$ 都正且不同，因为 $\eta^2\ne\eta^{\pm1}$。若 $h=3$，则
$$
           N_c(1/3)=-4c(2c^3-13c^2+17c-8)\ne0 .
$$
括号内的正整数根只能整除八，四和八均不是根。因此 $a_2\ne0$。合用 G1888b 得
$$
          \boxed{\quad r_0>0,\quad\eta\ne1
                                \ \Longrightarrow\ L=1 .\quad} \tag{1889a}
$$
