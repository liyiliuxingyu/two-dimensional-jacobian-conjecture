# 从一元多项式直接取得中间域的第二个坐标

## G6283a　用迹平均

满足 G6282 时令
$$
        t=Q(x),\qquad
        z=\frac1k\operatorname{Tr}_{L/E_0}
                                \left(\frac{y}{Q'(x)}\right).
$$
有 $[t,y/Q'(x)]=1$。因正规闭包的各个 $E_0$ 嵌入固定 $t,U,V$，也保持括号，故 $[t,z]=1$。在 $L$ 内即 $Q'(x)z_y=1$，从而
$$
              z=y/Q'(x)+R_0(x),\qquad R_0\in\mathbb C(x).
$$
因此 $L=\mathbb C(x,z)$，而 $[\mathbb C(x,z):\mathbb C(t,z)]=k$，得到
$$
                    \boxed{\quad E_0=\mathbb C(t,z),\qquad
                             dt\wedge dz=dx\wedge dy .\quad}
$$
这里 $z$ 不要求在原平面处处正则。

## G6283b　与最小反例比较

[G345](../contact-20261220/cyclic20.md) 先取固定次数比的矩形最小反例，用中间曲面的直线纤维化证明每个真中间域都只能给单中心循环商。这里不作最小性假设，只从 $x$ 极轴的像判别何时有这样的单变量底。一般 $Q$ 可以有多个临界点，尚未证明它等价于幂函数。

在上述坐标中，$U,V$ 属于 $\mathbb C(t)[z]$，因为代 $y=Q'(x)(z-R_0(x))$ 后它们在 $\mathbb C(x)[z]$ 内，同时属于 $\mathbb C(t,z)$。多项式除法可在底域上完成。首系数满足
$$
          [y^{pB}]U=\frac{([z^{pB}]U)(Q(x))}{Q'(x)^{pB}} .
$$
该式可继续在每个有限根处比较零极阶。
