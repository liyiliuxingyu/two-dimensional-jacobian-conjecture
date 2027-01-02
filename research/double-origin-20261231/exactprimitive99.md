# 在任意亏格的伴随曲线上直接积分

## G6552a　含平方根的一项

在 G6551 的函数域内有
$$
           z^{-2}=\lambda+\frac c2 X^{-a},\qquad
            d(z^{-1})=-\frac{ac}{4}\,zX^{-a-1}\,dX .
$$
故在 $X,z$ 上写出的微分
$$
      y\,dx=\frac1{C_*}\big(z-\gamma(X)\big) X^{-a-1}dX
$$
有如下全局有理原函数，
$$
      \mathcal H=\frac1{C_*}\left(
       -\frac{4}{ac z}
           -\sum_{j=0}^{a-1}\frac{\gamma_j}{j-a}X^{j-a}
                                    \right).
$$
G6547 给 $\deg\gamma\le a-1$，所以无对数项。这里从方程直接得到 [G6362](../conjugate-traces-20261231/exactdx96.md) 的结论，没有预设亏格零。

## G6552b　极点只可能在有限参数零

当 $r=-z$ 趋无穷时，$X$ 趋 $2\lambda X^a+c$ 的根，$\mathcal H$ 正则。在 $X$ 的两个极点处 $z$ 有非零有限值，$\mathcal H$ 仍正则。故非常数原函数的全部极点都在 $X=0,z=0$ 上方，参数 $r=0$ 有限。

$\mathcal H$ 非常数，因为 $z\notin\mathbb C(X)$，所以 $y$ 不恒为零，$dX$ 也非零。这一显式原函数说明即使伴随曲线亏格任意大，单靠原函数存在也不会在该方程族中造成矛盾。
