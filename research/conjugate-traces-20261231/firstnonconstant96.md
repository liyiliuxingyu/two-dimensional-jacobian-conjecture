# 有理函数的无穷局部次数决定首个变化位置

## G6303a　不必先分类有理函数的分解

在 G6302 任选分式线性坐标使 $Q(\infty)=\infty$。设 $Q$ 在无穷的局部次数为 $\rho$，则可写
$$
        Q=A_0/B_0,\quad A_0\text{ 首一},\quad
        \deg A_0=m,\quad\deg B_0=m-\rho .
$$
现在首一化无须再除，$\overline H$ 等于
$$
          C(Z) A_0(Z)-Q(x) C(Z) B_0(Z),
                    \quad C(Z)=\prod_{A_c>B}(Z-c)^{d_c}.
$$
第二项的 $Z$ 次数正是 $k-\rho$。所以 $\overline a_i$ 在 $i<\rho$ 时都是常数，且
$$
                \overline a_\rho=\alpha-\beta Q(x),
                 \quad \beta=\operatorname{lc}(B_0)\ne0 .
$$
乘上可能很大的固定因子不改变第一次变化的位置。

## G6303b　两个相反方向的估计

设 $\deg R>1$。由 [G6284](../omitted-exponents-20261231/uniqueaxis95.md)、[G6285](../omitted-exponents-20261231/firstpole95.md)，$i<\min(k,E)$ 的原系数已是常数，故 $\rho\ge\min(k,E)$。从另一面，$Z_0=\Phi\circ Q$ 在无穷的局部次数为 $E$，故 $\rho\mid E$，又 $\rho\le m\le k$。于是
$$
             \rho=\min(k,E)=l .
$$
最后一等式是 G6298 的独立计数。即使在某个中间层上省去不止一个支撑项，仍有这些限制。
