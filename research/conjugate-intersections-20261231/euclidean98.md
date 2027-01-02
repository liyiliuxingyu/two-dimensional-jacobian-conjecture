# 共轭集合上的欧氏距离

## G6453a　去掉共同的正方向

在 $X$ 的实数值除子空间内令
$$
        \overline A=A_\Omega/M,\qquad z_i=A_i-\overline A .
$$
所有 $z_i$ 都垂直于有正平方的 $\overline A$。在其正交补取内积 $\langle u,v\rangle=-u\cdot v/h$。由 Hodge 指标定理这是正定内积。G6451 给出
$$
 \langle z_i,z_j\rangle=\frac{r_K}{M}-d_{ij},
 \qquad \|z_i-z_j\|^2=2d_{ij},\qquad\sum_i z_i=0 .
$$
因此 $d_{ij}$ 是距离平方的一半，平方根满足三角不等式。并未断言 $d_{ij}$ 自身满足三角不等式。

## G6453b　无需同时解消群作用

以上 Gram 矩阵在 $G$ 下不变。于是 $z_i\mapsto z_{gi}$ 保持每个线性组合的范数。零向量的任何表示都送到零向量，所以在它们张成的实空间中给出正交表示。

对实数 $t_i$ 且 $\sum t_i=0$ 有
$$
                  \sum_{i,j}t_it_j d_{ij}
                           =-\Big\|\sum_i t_i z_i\Big\|^2\le0 .
$$
等号要求 $\sum_i t_i A_i$ 数值为零，不要求各 $t_i$ 为零。这容许依赖类内部的关系，也容许不同依赖类之间的额外关系。
