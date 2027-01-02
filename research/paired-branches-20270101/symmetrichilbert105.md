# 两个取整除子的维数逐级相同

## G7054a　交换两个投影

由 G7032，$\mathcal V_t$ 的定义对两个目标完全对称。特别对 $0\le t<\min(u,v)$，
$$
  \dim L\left(C_F,\left\lfloor(t/v)D_G\right\rfloor\right)
  =\dim\mathcal V_t=
  \dim L\left(C_G,\left\lfloor(t/u)D_F\right\rfloor\right).
$$
两族一般纤维的亏格、极点数、极阶和取整损失都可以不同。两边同一个向量的识别由全局多项式给出。若 $t_1+t_2<\min(u,v)$，两个向量的乘积也由相同的多项式乘法识别。

若 $u<v$，则 $t=u$ 时右侧维数比左侧恰多一，来自 G7053b 中的限制核。$v<u$ 时交换两边即可。

## G7054b　对增长位置的限制

任一有界 $t$ 区间内，正组只有有限个，且 $\nu_i(P)$ 在固定有理格中。故 $\mathcal V_t$ 只有有限个增长位置。对 $t>0$，记 $\mathcal V_{<t}$ 为此前各空间之并。若 $0<t<\min(u,v)$ 且 $\mathcal V_t\ne\mathcal V_{<t}$，在每一族一般纤维上必须至少有一个极点在此权增加整数配额。

由 G7046，长轨道点的配额为 $\lfloor tz\rfloor$，短轨道点为 $\lfloor tz/s\rfloor$。这个限制独立于两族的极点是否位于同名轴上。以下进一步控制每个增长位置最多有多少个新维数。
