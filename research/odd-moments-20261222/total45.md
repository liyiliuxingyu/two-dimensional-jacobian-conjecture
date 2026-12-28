# 在两个高重底值上计算局部长度总和

## G1710a　不再要求中心对称

取 [G1399](../heights-20261222/contrast41.md) 的输入，允许 $r_0=0$ 以及 $\eta\ne1$。本章使用 (1700) 的整数，不用 (1700b)。用 [G976–978](../lines-20261221/resultant36.md) 的无穷轴坐标 $s=1/t,\ v=z_{\rm old}/t$，与 G1706 的 $x$ 对应的是 $v$。两切向导数在轴上的首项系数非零，故结式的阶等于各局部长度之和。也可直接用首一化后的第一导数取商，在该有限自由模上乘第二导数，行列式为结式乘单位，模 $s$ 的不同根分开计长。由 (978) 得
$$
      \sum\Delta_\alpha=D-e-1,\quad D=2pq kL/d,\quad
                    \mathcal M=(e-1)N-D+2 .                  \tag{1710}
$$
此处 $D$ 为映射次数的表达式，非 G1682 的 Laurent 多项式。

## G1710b　消去两个大次数

记 $z=qL/d$，则
$$
   z=\min(A-\tau/d,C)\ge1,\quad
   pL/d=c-1-\tau/d-z,\quad j=c-2 .
$$
因 $d>\tau$ 且 $\tau>0$，有
$$
       \frac{N'}{jN}=\frac{c-1-\tau/d-z}{(c-2)z}<\frac1z .
$$
又 $k\tau=cd-L$，把 (1710) 除以 $N=2cq$ 得
$$
 \frac{\mathcal M}{N}
    =1-\frac1c-\frac{L}{cd}+
                 \left(2-\frac1c\right)z+\frac{1}{cq}
       <1+2z .                                                \tag{1710a}
$$
这些计算保留 $r_0$，不把 $\tau/d$ 换成其渐近值。
