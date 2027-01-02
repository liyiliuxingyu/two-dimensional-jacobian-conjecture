# 用两个幂级数表示矩阵

## G7563a　前五列只用五阶以内的系数

令 $w_i=[t^i]g^{1/r}$，约定负下标取零，则 $h=\sum_{i\ge0}w_i q^{3-i}$。按 [G7562](constraint111.md) 的顺序，前五列第 $i$ 行为
$$
 \begin{aligned}
 M_{i1}&=\tfrac12\big(r(r-1)\epsilon^2+\kappa^2(2-i)\big)(3-i)w_i,\\
 M_{i2}&=\big(-(r-1)\epsilon-\kappa(3-i)\big)(4-i)w_{i-1},\\
 M_{i3}&=\tfrac12(5-i)(4-i)w_{i-2},\\
 M_{i4}&=(4-i)w_{i-1},\\
 M_{i5}&=(2/L-3+i)w_i .
 \end{aligned}
$$
这里行下标从零起，列从一起。尤其 $i=0$ 时中间三列都为零。

## G7563b　第六列取到恰好够用的尾项

置 $c_j=[t^{3L-j}]g^{L/r}$，故 $R=\sum_{j\le2}c_j q^j$。由 [G7560](secondtail111.md)，$w_m c_j$ 对应次数为 $j+1-m$。于是
$$
             M_{i6}=\sum_{m=0}^i
                 \left(3-m-\frac{2+m-i}{L}\right)w_m c_{2+m-i} .
$$
这个和中最小下标为 $-3$，只须取 $g^{L/r}$ 到 $3L+3=6r$ 次。无需知道完整 $h$。所用两个幂均取常数项一，故在特征零无歧义。
