# 有主部的单临界点模型

## G6735a　显式表达和次数

令 $s=r/W_b$，$m\ge2$。由 G6734，
$$
 \begin{aligned}
   z&=b+cT^d(1-s^a),&
   u&=h B_{a,m}(s)/(z-b)^m,\\
   s&=\frac{c^{m-1}}{d k_{a,m}h}
                      T^{(m-1)d+1}(w-\beta).
 \end{aligned}
$$
$N=a(m-1)+1$ 是 $B_{a,m}$ 的次数。在 $\mathbb C(z)$ 上先添 $s$ 再添 $T$，得到
$$
             [\mathbb C(z,s):I]=N,\quad
             [J:\mathbb C(z,s)]=d .
$$
第二式因 $T^d=(z-b)/(c(1-s^a))$ 对 $z-b$ 的阶为一。若 $d>1$，有非平凡循环上段。

## G6735b　一次顶点幂的图数下界

若 $d=1$，对每个 $\zeta^a=1$，$B_{a,m}(s)-\zeta$ 在 $\zeta$ 恰有 $m$ 重，另有 $N-m=(a-1)(m-1)$ 个普通单根。对普通根 $\tau$ 取 $s=\tau+T^mY$。计算同 G6716。沿 $T=0$ 用 $u-\zeta h/(z-b)^m$，在 $s^a=1,\ T\ne0$ 处改用对应符号的图。G6730 保证这些图都可用。于是目标坐标对正则，且面积为非零常数乘 $dY\wedge dT$。不同 $\tau$ 给出不同平面图，至少有
$$
                         a(a-1)(m-1)
$$
张。因此 $X_J$ 不可能是一张平面。
