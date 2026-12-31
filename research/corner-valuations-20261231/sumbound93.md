# 不同层也可作一次总量检验

## G6119a　用非负向量测试

每条所选行 $\lambda$ 置 $z_\lambda=a\sqrt{k_j}$。则 $I^*_{\lambda\lambda}=z_\lambda^2$，同层交叉项为 $z_\lambda z_\mu$。跨层由 [G5481](../extra-meridians-20261231/readlevels85.md)，交叉项严格大于 $z_\lambda z_\mu$。因 G6117 每个 $\mathcal A_\lambda\ge z_\lambda^2>0$，可在矩阵不等式中取向量 $z_\lambda/\mathcal A_\lambda$，得
$$
               \sum_\lambda\frac{k_j a^2}{\mathcal A_\lambda}\le1 .
$$
若有不同层，则严格小于一。同层时 $I^*$ 仅秩一，此式与矩阵条件等价，可用加权 Cauchy 不等式检验。跨层只对非负向量使用逐项比较，未将两个矩阵的逐项大小当成半正定序。

## G6119b　一个没有分母的下界

由 G6118，$\mathcal A<(M-1)(M-2)/((E-1)H_r)$。因此只要有一条所选行，
$$
            \sum_{\lambda} (E-1)H_r k_j a^2 < (M-1)(M-2).
$$
单行时也可直接用
$$
              (M-1)\big((M-2)\mathcal C-2/B_1\big)\ge k_j a^2 .
$$
前两式对不同正幂部分的数据也能同时使用，是因为 G6113 从同一张正规闭包的共同解消开始。不同正幂部分的实际片集本身未必不相交。
