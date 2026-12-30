# 一个由分歧曲线确定的变化阶

## G3935a　回到任一仿射底

取 G3895 的任一 $t$，这里不要求长边选择。令 $\omega=dt\wedge dy$。记
$$
             w=\deg_y W,\quad v=\deg_y V,\quad
                         I=1+\deg_y K .
$$
$K\ne0$，故 $I\ge1$。任意在 $Z$ 上正则非常值的函数对 $y$ 的次数皆为正，否则它属于 $\mathbb C(t)$，但 $t:Z\to\mathbb P^1$ 满。由 G3934 及各真轴竖直，在一般 $t$ 上数零点得
$$
      I-1=\sum_{\Gamma\subset R}\deg(t|_\Gamma),
                                                               \tag{3935}
$$
其中次数在约化分量的正规化上取，常值取零。这里只在一般底值计数，曲线的有限多个无穷点、奇点和交叉点均避开。

## G3935b　在固定 W 时反解

取 $Y^w=W$，选 $Y\sim\lambda(t)y$ 的一支，$\lambda^w=[y^w]W$。固定 $W$ 求导，得
$$
            \left.\partial_t V\right|_W
                          =\frac{WK}{W_y}.
$$
右侧的 $Y$ 最高指数为 $I$，所以
$$
         V=\sum_{j>I} c_j Y^j+c_I(t)Y^I+\cdots,
              \qquad c'_I(t)\ne0 .
$$
更高次系数都是常数，因为系数域是 $\mathbb C(t)$ 的有限代数扩张，微分常数域仍为 $\mathbb C$。因此 $v\ge I$。与一般的有理反解不同，这里首个变系数的幂次必为正。此处无须假定 $t$ 与 $t^\iota$ 相异。
