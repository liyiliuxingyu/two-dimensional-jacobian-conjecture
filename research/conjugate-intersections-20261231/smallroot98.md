# 在无分歧补轴附近选择三次方程的小根

## G6502a　平移短边变量

固定任意 $\lambda\in\mathbb C$，在 G6501 的局部图中解
$$
                     w^3-3(v-\lambda)w+2z=0 .
$$
乘以 $\rho^a$，在 $\rho=0$ 得 $-3w=0$。故有唯一趋零的解析解，且
$$
       w\sim\frac{2z}{3(v-\lambda)},\qquad
       \operatorname{ord}w=a+s .
$$
这里的 $\sim$ 表示商趋一。只在附近平滑点的一张小图选择这个根，未假设它是原来 $v,z$ 的有理函数。令 $t=(w^2-v+\lambda)/2$，则
$$
             v=\lambda+w^2-2t,\qquad z=w^3-3tw .
$$

## G6502b　真正的横向局部参数

因 $t\sim-\rho^{-a}/2$，可对单位取解析根，取 $X=t^{-1/a}$。它是 $\rho$ 乘非零单位，故 $X$ 是横向局部坐标。固定另一轴向坐标 $\xi$，在该图中
$$
        dP\wedge dQ=6Jt\,dt\wedge dw
                   =-6aJ X^{-2a-1}dX\wedge dw .
$$
左端处处无零，因此 $\partial_\xi w|_X$ 在 $X=0$ 的阶恰为 $2a+1$。特别 $w$ 低于此阶的所有系数都是常数。
