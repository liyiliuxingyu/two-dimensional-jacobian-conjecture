# 从解消的整格再计算基本群阶

## G6480a　两个格

对 $r_I>0$，取 [G6387](../companion-contacts-20261231/exceptionalcycles97.md) 的极小解消 $Y$，严格变换 $D$ 和例外曲线 $E_i$。置
$$
        \Lambda=H_2(Y,\mathbb Z),\qquad
          E=\sum_i\mathbb Z[E_i],\qquad B=E+\mathbb Z[D].
$$
本章 $E,B$ 仅作格记号。G6469 已给函数域在有理曲线上的仿射直线纤维，故 $Y$ 有理。用公共解消和点爆破，$\Lambda$ 无挠且幺模，由除子类生成，$H_1(Y,\mathbb Z)=0$。$E$ 负定，$B$ 非退化，因 [G6390](../companion-contacts-20261231/positiveboundary97.md) 的 $D^*$ 与 $E$ 正交且平方正。

## G6480b　补集的第一同调

对 $P=E,B$ 中的任一格，设 $Z_P$ 为相应分量的并。由对偶性和相对同调正合列，
$$
      \Lambda\longrightarrow H_2(Y,Y\setminus Z_P;\mathbb Z)
          \longrightarrow H_1(Y\setminus Z_P;\mathbb Z)\to0.
$$
中间项等于 $H^2(Z_P,\mathbb Z)$，每条曲线给一个整生成元，第一箭头为各个交数。也可删去有限交点后用各法向圆盘的相对基本类计算，删点不改变这里的二次相对群。故第一同调为 $\Lambda\to P^\vee$ 的余核，按 G6479 和 G6471 对两种格都是阶 $\beta_I$ 的循环群。
