# 短截面上的第一项

## G3819a　按目标的高次坐标开根

固定短截面 $S_0$，其上 $h=c_*$。记
$$
           e=pl/g,\quad \rho=\operatorname{ord}_{S_0}(h-c_*),
                  \quad 1\le\rho\le2 .
$$
在 G3810 的局部坐标 $r,y$ 上，$U=r^{-pl}$ 乘解析单位。取 $R=U^{-1/(pl)}$ 的一支，则 $R/r$ 为单位。再取 $Y=R^{ql}V$。在原点这又是解析坐标，因两个新坐标分别是原坐标乘单位。于是
$$
                   h=R^{-l}\sum_{i,j\ge0} c_{ij}R^iY^j .
$$
$R^g$ 是给定底值时的本原参数 $U^{-1/e}$。对有限 $V$ 代入 $Y=R^{ql}V$，各个 $R$ 幂的系数均为 $V$ 多项式。非零者的指数必须是 $g$ 的倍数，由 [G3803](../split-scales-20261230/monomial64.md) 的相位识别，在一般 $V$ 上检验即可。

## G3819b　一个不能消失的系数

在 $R=0$ 上，$Y$ 对 $X$ 是单零，因为 $H_2$ 在零单零且 $H_1(0)\ne0$。而 $R^l h$ 在同一条线上是 $X^M$ 乘单位。故 $c_{0M}\ne0$，并且 $c_{0j}=0$ 对 $j<M$ 成立。于是
$$
  [R^{g\kappa l}](h-c_*)\ \text{是次数恰为}\ M\ \text{的多项式} .
$$
这是因为 $qlM-l=g\kappa l$，含 $R$ 正次幂的其他项不能抵消 $V^M$。因此 $\rho\le\kappa l$。记首系数
$$
        P_S(V)=[R^{g\rho}](h-c_*),\qquad
        \deg P_S\le \left\lfloor\frac{1+g\rho/l}{q}\right\rfloor .
$$
若 $\rho=\kappa l$，此处次数取等。
