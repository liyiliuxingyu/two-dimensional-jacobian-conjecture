# 常数差式时的间隙

## G5691a　从同一乘积向下估计

若 $K_i-K_j$ 为常数，G5690 中各因子的增长次数至多为 $qd_j\max(\rho_i,\rho_j)$。于是
$$
        I_{ij}/(d_i d_j)\le q\max(\rho_i,\rho_j)\le q/2 .
$$
若 $\rho_i\ne\rho_j$，两项的首次数不等，且至少一个为正，故首项不能相消，第一处不等式取等。若二者都为零，原曲线为两个不同的常数水平，确实不交。

## G5691b　由一个交数判别整个差式

综合 G5690，有
$$
     K_i-K_j\in\mathbb C
       \quad\Longleftrightarrow\quad
       I_{ij}/(d_i d_j)<q
       \quad\Longleftrightarrow\quad
       I_{ij}/(d_i d_j)\le q/2 .
$$
在这个范围中原方程同属 $\mathbb C[V,K_i]$。由于 $\mathbb C[U,V]$ 在该环上自由秩 $q$，交数被 $q$ 整除。故以严格低于 $q$ 的归一交数连边时，每个连通块都是完全图。

若两个端点不在同一块，任取各块的其他代表，归一交数不变。三个块之间的三个数中最大值至少出现两次，因为差式相加的权不超过两权之大者。这个论证没有断言块内各对都取相同交数。
