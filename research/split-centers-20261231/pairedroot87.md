# 二重首根先成对取舍

## G5572a　第一组方程只含两列

按 [G5068](../ramification-traces-20261230/lategaps80.md) 的五次初式，令 $r=\omega y_0$，有
$$
                 F_\omega(r)=r^5-5\omega^3 r+4\omega^3=0 .
$$
简单根处 $y_1=0$，因为原式没有一次修正。重根只能在 $\omega^3=1$ 处出现，且 $r=1$。中心一的二重轴不属普通部分。由 [G5069](../ramification-traces-20261230/thirdcenter80.md)，非平凡三次单位根处的两支有互为相反数且非零的 $y_1$。

G5571 的第一组至多有两列。有这些列时 $z\ge3$，故前两行已给 $Y_1(\omega)=0$。所以每对从二重首根分开的支同取或同舍。

## G5572b　单根的二次修正

对五次式的任一简单根，代入 [G5068](../ramification-traces-20261230/lategaps80.md) 取 $u^2$ 次得
$$
         c\,y_2=
           \frac{\omega y_0^3-3\omega y_0+2}
                        {3\omega(1-\omega y_0^4)}
          =\frac{\omega^{-2}r^3-3r+2}
                        {3\omega(1-\omega^{-3}r^4)} .
$$
另一方面，对任一中心取全部五根，$Y_2$ 之和为零。可直接对 $w$ 用 [G5560](../separated-heights-20261231/filledclusters86.md) 的整簇展开和 G5571 的第三部分比较，两次轴解的 $y$ 恒为一，也不贡献 $y_2$。因此成对的二重首根可按其余三个简单根的总和取负来计算。
