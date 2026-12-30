# 低次系数不容许短递推

## G4804a　排除任意平移

在 G4801 的条件下，对 $f=b,u$ 和任何 $s\ge0,\ n\ge1$，不可能有不全为零的 $x_0,\ldots,x_{n-1}$ 同时满足
$$
                \sum_{j=0}^{n-1} x_j f_{s+i+j}=0,
                         \qquad 0\le i<n .
$$
否则各式乘 $x_i$ 后相加即与 G4803 矛盾。[PositiveMoments.lean](PositiveMoments.lean) 用有限求和完成 G4802、G4803 和此推论的核验，共二十二条定理，见[输出](positivemomentslean.log)。输入为卷积与线性权两式。

## G4804b　回到多项式

在式 (4768) 下取 $s_0=\operatorname{ord}_0 B$，$P=-p/4$。由 [G4700](../odd-obstructions-20261230/bottomrun76.md) 及 [G4714](../odd-obstructions-20261230/renewal76.md)，
$$
           P_k=-(-3c)^k u_{k-1},\qquad 1\le k\le2s_0 .
$$
因此在 $1\le h\le h+2n-2\le 2s_0$ 时，矩阵 $(P_{h+i+j})_{0\le i,j<n}$ 非奇异。只需将非零因子分别移出行和列。实数矩阵的行列式非零在扩张到复数时保持，但原矩阵一般没有实数正定性。

以 $n=2$ 为例，可知 $P_{h+1}^2\ne P_h P_{h+2}$。取更大的 $n$，一次可限制许多项，仍不涉及特定的高次支撑。
