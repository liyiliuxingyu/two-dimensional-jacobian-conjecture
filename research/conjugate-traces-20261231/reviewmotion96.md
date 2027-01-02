# 两种方向约定下的偏移

## G6288a　从二形式复核

在复数域上，取 [G247](../rulings-20261219/rectangle18.md) 的矩形假想反例
$$
     dU\wedge dV=dx\wedge dy,\quad
    (D,N)=(pA,pB),\quad (D',N')=(qA,qB).
$$
两对数为矩形右上顶点，$A>B>0,\ p>q>1,\ (p,q)=1$。本卷用 $N$ 表示 $U$ 的纵次数，函数域次数另写。先回查前卷正段。令 $U=T^p,\ \Omega=UV$，在一支正段坐标上有
$$
        dx\wedge dy=\kappa\,dr/r\wedge dw .
$$
保持 $U$ 的值，在 $U_w\ne0$ 处 $dw/dr=-U_r/U_w$。故
$$
       r\frac{d\Omega}{dr}
       =rU\,\frac{V_r U_w-V_w U_r}{U_w}
       =-\frac{\kappa U}{U_w}.
$$
这给 [G6222](../omitted-exponents-20261231/deviation95.md) 的负号。若选了相反的底参数，$\kappa$ 也要按二形式一起改变。

## G6288b　积分为何变为正号

在 [G6221](../omitted-exponents-20261231/movingcollar95.md) 的严格内段，$r^{pd}w_0^{pm}=U/c_1$，故 $r w'_0=-(d/m)w_0$。于是
$$
       r\frac d{dr}\left(\Omega-\frac{\kappa}{pd}w_0\right)
                              =o(|w_0|).
$$
先取较低的内部指数 $\theta'$，同一条径线上 $|w_0|$ 随 $|r|$ 的负 $d/m$ 次幂变化。积分绝对值至多是相对误差上确界乘 $m/d$ 倍的末端模。因 $\theta'<\theta$，起点两项偏移都为低阶。这里的误差是在满足严格权差的闭区间上统一取的。节点端点仅用 [G3010](../local-fibres-20261227/interval56.md) 的常数倍估计。
