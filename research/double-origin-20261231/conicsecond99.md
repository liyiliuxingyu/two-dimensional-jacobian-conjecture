# 非零平移恰好对应非一次辅助多项式

## G6546a　剩余中没有常数根

G6545 的纵向剩余乘上 $\lambda^2-w^2$，可得
$$
             \big((\lambda-w)M^a+c\big)
             \big((\lambda+w)M^a+c\big) .
$$
一个固定复常数若是根，则会使其中一个因子关于 $w$ 恒零。一次项迫使该常数为零，常数项却是 $c\ne0$。由 [G6302](../conjugate-traces-20261231/residuefactor96.md) 得 $m_F=k_F=2a$。

若 $R$ 一次，则由 [G6304](../conjugate-traces-20261231/powerfactor96.md)，在无穷处剩余参数的局部次数恰为 $m_F$。由 [G6303](../conjugate-traces-20261231/firstnonconstant96.md)，应有 $\bar j=m_F=2a$。但 $\lambda\ne0$ 时 $\bar j=a$，矛盾。联合 G6545 得
$$
              \boxed{\quad \deg R=1\quad\Longleftrightarrow\quad
                                    \lambda=0 .\quad}
$$

## G6546b　剩余另一组根

$\lambda\ne0$ 时，G6540 另给 $E=a$。一组根为 $M^a=X^a$，对应固定 $z,w$ 的全部循环旋转。另一组满足
$$
                    M^{-a}+X^{-a}=-2\lambda/c .
$$
取倒数并以非零常数伸缩，得到 Fermat 曲线的一张开图。作为 $M$ 的方程它在 $\mathbb C(X)$ 上不可约。例如
$$
                   M^a=-cX^a/(2\lambda X^a+c)
$$
右边在每个分母零点有简单极点，取逆元后用 Eisenstein 判别。关于另一个变量的投影同理。这里的曲线描述剩余上的根对应，下一步才讨论原平面中实际的伴随曲线。
