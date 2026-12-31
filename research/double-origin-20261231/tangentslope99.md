# 面积形式确定剩余参数的一次项

## G6538a　重根分母

在 G6537b 的 $t,b$ 坐标直接微分，
$$
       \frac{\partial(u,z)}{\partial(t,b)}
        =\frac{-2b(4-b^2)+b(b^2-1)}{t^2}
        =\frac{6Z}{t^2}.
$$
因 $dU\wedge dV=dx\wedge dy$ 与 $du\wedge dz/Z$ 只差非零常数，$t=t(x)$，故
$$
                 b=\beta(x)+C\frac{t(x)^2}{t'(x)}\,y ,
                \qquad \beta\in\mathbb C(x),\quad C\ne0 .
$$
这里 $b$ 一开始是 $x,y$ 的有理函数。减去所示一次项后对 $y$ 的偏导恒零，特征零保证余项属于 $\mathbb C(x)$。

## G6538b　二次曲线

在 G6537a 的 $t,z$ 坐标有 $v'=-1/(2t)$，而 $du\wedge dD/T$ 拉回为 $-8\,dv'\wedge dz$。因此
$$
           \frac{du\wedge dD}{T}=-4t^{-2}\,dt\wedge dz,\qquad
                    z=\gamma(x)+C\frac{t(x)^2}{t'(x)}\,y .
$$
$C$ 是另一个非零常数。两种情形都不需要先假定原竖线到切线逆像的映射次数一。上述一次式本身就给出原域 $L=\mathbb C(x,b)$ 或 $\mathbb C(x,z)$。
