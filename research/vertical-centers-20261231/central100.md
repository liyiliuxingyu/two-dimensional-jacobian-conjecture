# 先把中心竖线单独提出

## G6608a　固定假设和次数

取 [G6579](../double-origin-20261231/eliminated99.md) 的二次底模型。记
$$
 \begin{aligned}
  &m\ge2,\quad a\ge1,\quad N=2m-1,\quad h=(m-1)a+1,\qquad cC\ne0,\\
  &b=\beta(X)+CX^h y,\qquad z=cX^a(1-b^2),\\
  &Z=B_m(b),\qquad u=\frac{C_m(1-b^2)}{c^m X^{ma}} .
 \end{aligned}
$$
$B_m,C_m$ 是 [G6574](../double-origin-20261231/hermite99.md)、[G6580](../double-origin-20261231/normpoly99.md) 的多项式，满足
$$
      B_m'=k_m(1-b^2)^{m-1},\qquad
      1-B_m^2=(1-b^2)^m C_m(1-b^2).
$$
$B_m$ 奇，$B_m(\pm1)=\pm1$，$C_m$ 的 $m-1$ 个根均简单且不为零或一。给定 $\beta\in\mathbb C(X)$，总有
$$
             \frac{dZ\wedge dz}{z^m}
                   =-a k_m C c^{1-m}\,dX\wedge dy .
$$

## G6608b　分清两种正则性

先只要求 $z$ 多项式。其 $y$ 常数项给出充要条件
$$
           \beta\in\mathbb C[X,X^{-1}],\qquad
                   \operatorname{ord}_0\beta\ge-\lfloor a/2\rfloor .
$$
必要性由任一有限极点的阶直接看出，充分性再看交叉项和二次项。约定零函数阶为正无穷。故到 $S_m=\{Z^2=1-z^m u\}$ 的有理映射在 $X\ne0$ 上处处正则无分歧。

到 G6611 以前不假设有目标 Keller 对。之后才额外要求存在 $S_m$ 上的正则函数对、其面积为给定面积的非零常数倍，且拉回到整张原平面没有极点。该额外条件并不直接保证 $Z,u$ 都是多项式。
