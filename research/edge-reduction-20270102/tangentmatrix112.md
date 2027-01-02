# 固定一个坐标后的可逆导数

## G7632a　射影图内的雅可比矩阵

在 [G7631](clusterfree112.md) 的条件下可以唯一取 $x_N=1$。对 $x_1,\ldots,x_{N-1}$ 的偏导矩阵为
$$
                     J_{ji}=j c_i x_i^{j-1},
                            \qquad 1\le i,j\le N-1 .
$$
在特征零中，其行列式为
$$
               (N-1)!\prod_{i<N}c_i
                         \prod_{1\le i<l<N}(x_l-x_i)\ne0 .
$$
每个解都孤立，且在权作充分小的变动时有唯一的邻近解。这里使用有限维复隐函数定理。正因为先固定了一个非零坐标，公共伸缩不会产生额外的核向量。

## G7632b　特征为素数时的范围

若域特征 $\ell>N$，同一行列式中的整数因子都为单位。在有非空子集和条件时，所有解仍是互异非零坐标。此时仅使用行列式非零，不使用复数域中的连续变形。

[WeightedRoots.lean](WeightedRoots.lean) 中的 $\mathrm{groupedZero}$、$\mathrm{momentDet}$ 和 $\mathrm{tangentInvertible}$ 分别核对成组方程的无核性、两侧缩放的行列式和可逆性。
