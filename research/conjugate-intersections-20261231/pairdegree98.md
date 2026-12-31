# 两个共轭横坐标的交数

## G6449a　直接由域次数计算

置 $d_{ij}=A_i\cdot A_j/h$。两个映射一起给 $X\to\mathbb P^1\times\mathbb P^1$。若像是曲线，一般点无逆像。若像是曲面，一般点的逆像长度为函数域次数。故
$$
          d_{ij}=
          \begin{cases}
           0 & x_i,x_j\text{ 代数依赖},\\[2mm]
           [\mathcal N:\mathbb C(x_i,x_j)]/h & \text{其余情形}.
          \end{cases}
$$
于是 $d_{ij}=d_{ji}\ge0$，$d_{gi,gj}=d_{ij}$。分母用指定原片的稳定子阶，因所有稳定子共轭。

## G6449b　零交数不是指数一

至少一对 $d_{ij}>0$。若否，所有 $x_i$ 都在 $\mathbb C(x)$ 上代数，$x$ 对 $K$ 的首一式系数就在 $\mathbb C(x)$ 内。这些系数不能全为常数，违反 [G6384](../companion-contacts-20261231/basefield97.md)。因此 $A_\Omega=\sum_i A_i$ 有正平方。

由传递性，$A_i\cdot A_\Omega$ 与 $i$ 无关且严格正。若 $d_{ij}=0$，则 $A_i-A_j$ 与 $A_\Omega$ 正交，且平方零。Hodge 指标定理给
$$
               d_{ij}=0\quad\Longleftrightarrow\quad A_i\equiv A_j .
$$
这是数值等价判据。若两个横坐标代数依赖，不能把第二行的有限次数公式外推到第一行。
