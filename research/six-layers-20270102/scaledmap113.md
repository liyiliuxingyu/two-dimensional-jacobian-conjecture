# 确定目标乘子和两处横坐标

## G7664a　保留首一化后的形状

以 [G7663](fourroot113.md) 第一节变换结束后的坐标为旧坐标，改置
$$
        X'=\alpha X,\quad q'=\alpha q,\quad
        P'=\alpha^3P,\quad t'=t/\alpha,\quad s'=s .
$$
两个新目标为
$$
   F'(X',s)=-\alpha^{33}F(X'/\alpha,s),\qquad
   G'(X',s)=-\alpha^{21}G(X'/\alpha,s).
$$
原来最高 $p$ 次的系数为 $(-1)^{11},(-1)^7$。两负号使首式均首一，而反序式的第 $i$ 次系数恰乘 $\alpha^{4i}$。特别是一次归一已经实现。

## G7664b　变换后的图与行列式

去掉撇号，有
$$
           X=z^3q+bz^2-\ell,\qquad
           P=(1-z)q^3-dq^2+Bq ,
$$
其中新系数依次为 $\alpha b,\ell=\alpha,\alpha d,\alpha^2 B$。$F,G$ 在 [G7449](../mixed-primitives-20270102/xyregular110.md)、[G7455](../mixed-primitives-20270102/lowchart110.md)、[G7472](../mixed-primitives-20270102/targetpoly110.md) 的三张图中仍是多项式。

由链式法则，旧的行列式若为 $\lambda X$，则新行列式为 $\lambda\alpha^{52}X$。以下只用到该乘子非零和右端恰为 $X$ 的倍数。
