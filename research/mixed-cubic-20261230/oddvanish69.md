# 余一类的奇数下降

## G4136a　第一层

先设 $h\equiv1\bmod3$。此时 $\alpha=p/3$ 非整数，$\alpha_1=(p-1)/3$ 是整数。定义
$$
        H_j y=3F y'-jF'y,\qquad K_j y=2G y'-j G'y .
$$
各层满足 $H_{p-i}Y_i+K_{p-i+1}Y_{i-1}+L_{p-i+2}Y_{i-2}=R_i$。前两层未用到 $L$，故 [G4106](../punctured-chart-20261230/firstsize68.md) 的第一层论证照用。具体地，$Y_0$ 恰为 $n-1$ 次，$Y_1$ 至多 $n-2$ 次。先减去 $V^{\alpha_1}$ 的倍数，[G4084](../punctured-chart-20261230/neighbors68.md) 的两项行列式 $b(1-4b)\ne0$ 给
$$
                             G=0,\qquad Y_1=0 .
$$
后一个等号还用 $H_{p-1}Y_1=0$ 及消去的初值。

## G4136b　第三层

现在 $H_{p-3}Y_3=R_3$。若 $d_1\ne0$，则 $3(n-3)-2(p-3)=h>0$ 给 $\deg Y_3=n-3$。在零点与 $F^{\alpha-1}$ 比较，必须有
$$
                       [t^{n-2}]F^{\alpha-1}=0 .
$$
但这就是 [G4084](../punctured-chart-20261230/neighbors68.md) 的非零系数 $l$。故 $d_1=0$。$p-3$ 不被三整除，因 $F$ 无重根，第三层齐次方程只有零解。由此 $V=Y^3F+Y(c+t)$，它在 $(Y,X)\mapsto(-Y,-X)$ 下变号。
