# 普通底值附近的分母

## G3976a　选择正则的纤维坐标

取 $c\ne\beta$，且在 $a\ne0$ 时再要求 $c\ne\gamma$。称之为普通底值。因 [G3964](../volume-form-20261230/polefactor66.md)，$t:X\to\mathbb A^1$ 在此没有退化。按 [G246](../rulings-20261219/norm18.md) 的 G246d 所用的局部平凡性，缩小到 $c$ 的邻域取正则纤维坐标 $y_c$ 使 $\omega=dt\wedge dy_c$。这与一般坐标 $y$ 只差 $\mathbb C(t)$ 的平移，因而 $L,H_0,C$ 均不改变。

将 $T-\beta$ 在 $\mathbb C(t)(y_c)$ 写成
$$
                 T-\beta=C(t)\frac{P(t,y_c)}{Q(t,y_c)},
$$
其中 $P,Q$ 互素，关于 $y_c$ 都首一，$\deg Q-\deg P=r$。在 $X$ 中 $T$ 的极点属于 $H$ 的零集，由 [G3964](../volume-form-20261230/polefactor66.md)。故 $Q$ 整除 $(H/H_0)^j$，$j$ 充分大即可。因 $H_0(c)\ne0$，被除式首一且在 $c$ 整，其首一因子 $Q$ 也整。

## G3976b　分子也整

$H^j T$ 对足够大的 $j$ 在 $X$ 上正则。故在 $X_c$ 的一般点 $T$ 无极，因为 $H_0(c)\ne0$。由 $C(c)\ne0,\infty$ 得 $P$ 在 $X_c$ 的一般点亦无极，因 $y_c$ 的剩余超越，这等价于每个系数在 $c$ 整。于是沿任何 $t\to c$、$y_c$ 有极的赋值，两首一式的最高项都严格占优。
$$
         (T-\beta)y_c^r\longrightarrow C(c),\qquad
                           H/y_c^s\longrightarrow H_0(c).
$$
