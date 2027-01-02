# 基本群阶的平方整除两种行列式

## G6481a　饱和指数

记 $\bar P=(P\otimes\mathbb Q)\cap\Lambda$，沿 G6480。由于 $\Lambda/\bar P$ 是自由群，$\bar P$ 上任何整数线性泛函可以延拓至 $\Lambda$。幺模性给
$$
       [\bar P:P]=[P^\vee:\operatorname{im}(\Lambda)]=\beta_I .
$$
中间的指标可在 Smith 标准形中逐个主因子查得。对 $B$ 也可直接看出与 $E$ 同指标。由极化 $A$ 满足 $A\cdot D=1$、$A\cdot E_i=0$，$\bar B$ 中任一向量的 $D$ 系数必是整数，故 $\bar B=\bar E+\mathbb Z[D]$。

## G6481b　两种分母

记 $M_I=(-E_i\cdot E_j)$，$\eta_I=(D^*)^2>0$。交矩阵换基 $D\mapsto D^*$ 的行列式为一。于是
$$
       N_I=\frac{\det M_I}{\beta_I^2}\in\mathbb Z_{>0},
       \qquad
       c_I=N_I\eta_I\in\mathbb Z_{>0}.
$$
两数分别是 $\bar E,\bar B$ 的交行列式绝对值。由 [G6390](../companion-contacts-20261231/positiveboundary97.md)，$r_I c_I\le N_I$。原目标平面情形 $\beta_K=c_K=1$，$N_K=r_K$，与 [G6405](../companion-contacts-20261231/planebasis97.md) 一致。对一般层不能只计算相邻曲线的权而忽略 $\beta_I$。
