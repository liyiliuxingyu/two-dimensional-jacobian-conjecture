# 从有限和核对相邻递推

## G4131a　以二项系数作基

另查 [G4121](../punctured-chart-20261230/finitehyper68.md)。本章 $C,d>0$，先任取，设
$$
           P_j(z)=\sum_{i=0}^j(-1)^i\binom ji
                               \frac{(d)_i}{(C)_i}z^i .
$$
$(d)_i$ 为上升阶乘。欲核对
$$
     (j+C)P_{j+1}=(2j+C-(j+d)z)P_j-j(1-z)P_{j-1}.
$$
$j=0$ 可直接核对。$j\ge1$ 时取 $i=1,\ldots,j+1$。右端来自显式 $z$ 因子的部分，除以 $(-1)^i(d)_i/(C)_i$ 后等于
$$
 \frac{C+i-1}{d+i-1}
  \left((j+d)\binom j{i-1}-j\binom{j-1}{i-1}\right)
       =(C+i-1)\binom j{i-1} .
$$
区间以外的二项系数取零，故末个下标也成立。

## G4131b　补上另两项

右端其余两项的对应值为
$$
    (2j+C)\binom ji-j\binom{j-1}i=(j+C+i)\binom ji .
$$
用 $i\binom ji=(j-i+1)\binom j{i-1}$，两部分之和为 $(j+C)\binom{j+1}i$，恰好左端。常数项直接相等。此核对没有调用生成函数。

若 $z\ne1$，在 $j\ge1$ 时可以由 $P_{j+1},P_j$ 回算 $P_{j-1}$，故两个相邻零会与 $P_0=1$ 冲突。
