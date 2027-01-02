# 按低重根单独计入平方误差的极阶

## G7420a　一般的极阶上界

记 $f_a=\lfloor(k+1)d_a\rfloor-j_a$，$\epsilon_a=\lfloor2d_a\rfloor\in\{0,1\}$。由 [G7415](lowbound110.md) 至 [G7419](rootratio110.md)，
$$
 \begin{aligned}
   \operatorname{pole}_a E
      &\le M_a=\max\{0,\,2f_a-2,\,2e_a-2+\epsilon_a\},\\
   \deg\left(E\prod_{a\in J}(x-a)^{M_a}\right)
      &\le 2D+2+\sum_{a\in J}M_a .
 \end{aligned}
$$
第二行括号内是多项式，若非零则其次数非负。$d_a<1$ 给 $e_a\le f_a\le e_a+1$。特别 $e_a=0$ 时 $M_a=0$，即使 $C$ 在该处真的有简单极，$\eta$ 的强制零点也将它消去。

## G7420b　统一的充分条件

因为 $h$ 与用于清分母的因子 $\prod_{a\in J}(x-a)^{M_a}$ 互素，高重根的每个零都保留。于是
$$
            R>2D+2+\sum_{a\in J}M_a\quad\Longrightarrow\quad E=0 .
$$
若能独立证明 $W$ 在低重根处正则，上式中可以把 $M_a$ 改成 $\max(0,2e_a-2+\epsilon_a)$。此处先按较弱但已证明的估计继续，不将这一加强当作前提。
