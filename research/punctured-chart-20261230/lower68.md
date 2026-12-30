# 对二次幂级数降低一次指数

## G4086a　用相邻两个值作输入

设 $D=C F^\theta$，$C$ 为常数，记 $D_j=[t^j]D$，$Z=\theta D/F$。由 $D'=(1+2bt)Z$ 与 $2\theta D-tD'=(2+t)Z$ 得
$$
             Z_{n-1}+2b Z_{n-2}=n D_n=:s_1,\qquad
             2Z_{n-1}+Z_{n-2}=(2\theta-n+1)D_{n-1}=:s_2 .
$$
所以
$$
        Z_{n-1}=\frac{2b s_2-s_1}{4b-1},\qquad
        Z_{n-2}=\frac{2s_1-s_2}{4b-1},\qquad
          Z_n=\theta D_n-Z_{n-1}-b Z_{n-2}.
$$
这套公式可直接用于任意常数倍，并不需要知道常数 $C$。

## G4086b　继续向下取系数

必要时用 G4084 的递推在指数 $\theta-1$ 处向下计算，
$$
       Z_{j-2}=\frac{j Z_j-(\theta-j) Z_{j-1}}
                         {b(2\theta-j)} .
$$
余二类中这里出现的 $\theta$ 只取 $\alpha-1,\beta$ 及其减去整数的值，$2\theta$ 与 $\theta$ 都非整数。故所有分母非零，亦可把 $Z$ 除回 $\theta$，迭代生成 $D/F^v$ 的系数。计算中 $h\ge2$，第五层的最小下标要另查是否非负，见 G4092。
