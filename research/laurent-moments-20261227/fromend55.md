# 一般平面反例在每个外端都给出一张 Laurent 图

## G2832a　以目标坐标作超越参数

接回 [G247](../rulings-20261219/rectangle18.md) 的归约，行列式一，矩形顶点为 $(pA,pB),(qA,qB)$，其中 $A>B>0,\ p>q>1,\ (p,q)=1$。本节的 $p,q$ 已换回此记号。固定超越的 $U=S$。沿 $V$ 的一个极端，由 G244c、G247c，$x$ 趋于首系数的高重根 $c$。写
$$
          x=c+\rho^a,\qquad V=v\rho^{-d}+\cdots,
                    \qquad a,d>0,\quad v\ne0 .
$$
在代数闭包 $\overline{\mathbb C(S)}$ 上取局部参数，吸收单位的 $a$ 次根即可。$\partial_S$ 分别对系数求导。外积给
$$
              \partial_S y=-\frac{\partial_\rho V}{a\rho^{a-1}} .
$$
故 $y$ 在 $\rho^{-a-d}$ 处首次有非常数系数，更低各项都在 $\mathbb C$。确实代数扩张中的导数常数仍是 $\mathbb C$。

## G2832b　不再固定纤维

把更低项之和记为 $P(\rho)$。将 $y=P(\rho)+\rho^{-a-d}z$ 代入原多项式，$z$ 改取自由变量。所得 $U,V$ 在 $X=\rho^{-1}$ 的最高指数分别为零和 $d$，因为非零首多项式不可能在上述非常数系数处消失。$U$ 的零次项 $H(z)$ 非常数，否则不能给出 $S$。由 G2753a 或直接比较最高外积，$H$ 为一次式且 $V$ 的首系数为常数。

于是可取 $\eta\ne0,\ \beta\in\mathbb C$，重新写成
$$
 \begin{gathered}
      x=c+X^{-a},\qquad y=P(X^{-1})+X^{a+d}(\eta z+\beta),\\
      U=z+\sum_{i>0}X^{-i}F_i(z),\qquad
      V=-\gamma X^d/d+\cdots,\qquad [U,V]=\gamma X^d,
                         \quad\gamma=-a\eta .                \tag{2832}
 \end{gathered}
$$
这里 $X$ 是有限开根后的坐标，原平面上未必能取为有理函数。
