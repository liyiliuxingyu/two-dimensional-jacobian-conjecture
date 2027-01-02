# 一次辅助多项式的切线参数

## G6495a　先求重复次数

设 $r_F=2,\ \deg R=1$。以 $X=x-c$ 使首项唯一高重根为零。由 [G6317](../conjugate-traces-20261231/linearinvariant96.md) 令
$$
            a_F=[L:F F_x]=\gcd(|\operatorname{Aut}_K L|,m_F).
$$
一般原线 $X=c_1,c_2$ 的超平面截面相同，当且仅当 $c_1^{a_F}=c_2^{a_F}$。确实两截面相同则在 $W_F$ 中一般点相同。按 [G6397](../companion-contacts-20261231/ordinaryvertical97.md) 的原线反演，存在一个固定 $F$ 的嵌入把横坐标送到代数依赖的横坐标，并在 $c_1$ 专门化为 $c_2$。由 [G6317](../conjugate-traces-20261231/linearinvariant96.md) 它就是全局循环自同构。反向由该子群在普通线上的仿射一次作用。

## G6495b　投影只在两端全分歧

所以对偶曲线正规化的一次参数为 $w=X^{a_F}$。按 [G6428](../companion-contacts-20261231/dualdegrees97.md) 的无基点次数证明，切线族次数和到固定线的投影次数分别为
$$
              h=k_F/a_F,\qquad \mu=m_F/a_F .
$$
由于 [G6304](../conjugate-traces-20261231/powerfactor96.md) 的剩余坐标可取 $Q_0=X^{-m_F}$，这次投影是 $w^{-\mu}$。若 $\mu>1$，只有两个分歧值，各有一个全分歧原像。

由 [G6432](../companion-contacts-20261231/nodeone97.md)、[G6433](../companion-contacts-20261231/nodetwo97.md)，一次分母和两个不同分母根的情形都不可能。[G6434](../companion-contacts-20261231/cuspsplit97.md) 的重根情形 $L(u)=A u+B+C/u+D/u^2$ 还必须 $C=0$。这里没有令 $F\subseteq F_x$，这在一次情形下未经证明。
