# 用二形式计算曲面上的典范交数

## G7212a　新盘分量的二形式阶数

令 $K_X$ 取有理二形式 $dx\wedge dy$ 的除子。在 G7211 的 $V_O$ 处写 $w=t^{-rl},\ y=b+w^\theta Y$。有限底值有 $x=c+t^{rl}$，无穷处 $x=t^{-rl}$。故
$$
         dx\wedge dy=\pm rl\,t^{rl(\varepsilon_c-\theta)-1}
                                        dt\wedge dY .
$$
这里 $b$ 只随 $t$ 变化，不贡献外积。该阶数已经是原曲面上的整数阶数。具体地，取 $V_O$ 的局部参数 $z$ 与剩余非常数的正则函数 $h$，在一般点 $dz\wedge dh$ 为二形式生成元。由 G7211 的值群，代入后 $z=t\,u(Y)+O(t^2)$，$u\ne0$。$h$ 的剩余在 $\mathbb C(Y)$ 中非常数，特征零下导数非零。因此 $dz\wedge dh$ 代入后仍为零阶，说明计数未多乘覆盖次数。

## G7212b　所有非零项

未吹起时 $dx\wedge dy$ 的除子只在两条无穷线上。点吹起新增的例外曲线全是相对于 $x$ 的竖直曲线。故 $K_X$ 中唯一可能的水平项 $Y_\infty$ 与 $D$ 交数为零。由 G7211 与 G7170，
$$
       \boxed{\quad K_X\cdot D=\sum_{c,O}
           \big(rl(\varepsilon_c-\theta)-1\big)N/l
                   = H'=2\delta-2 .\quad}
$$
这只用赋值和交数，没有以存在全局辅助函数为前提。尤其 $\mathcal U=\mathbb C$ 时仍可进行以下计算。
