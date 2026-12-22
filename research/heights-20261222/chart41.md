# 斜率分子与分母互素的局部图

## G1352a　选择一条轴

设 $X$ 有极的某条轴满足
$$
     R=-\operatorname{ord}_{D_i}X,\qquad s=\operatorname{ord}_{D_i}Y,
         \qquad \gcd(R,s)=1,\qquad f_i=u_i=1 .
$$
此处 $R$ 只表示正整数。记横向指数为 $e$。按 [G248b](../rulings-20261219/orders18.md)，在轴一般点取横向根 $z$ 及沿轴参数 $w$，
$$
      X=z^{-R},\qquad Y=A(z)+z^{R+e}w,\qquad
                \operatorname{ord} A=s,\quad\deg A<R+e .
                                                               \tag{1352}
$$
系数为常数，$R<s<R+e$。因为 $dX\wedge dY$ 的零阶是 $e-1$，$Y$ 中沿轴第一个可变系数恰在 $R+e$ 处。可把更高项并入 $w$，使之成为局部坐标。

## G1352b　轴参数的次数

代入后 $\widetilde F=(\widetilde P,\widetilde Q)$ 是 $z,w$ 的多项式。它先验为 Laurent 多项式，负幂系数在一般轴点附近恒零，遂全部为零。$w$ 给出轴上的双有理参数。具体地，任一 $\mathbb C(X,Y)$ 内沿轴为单位的函数代入 (1352)，取常数项得到 $\mathbb C(w)$ 中的有理函数。反向取 $R$ 次单位根旋转的乘积
$$
                \prod_{\zeta^R=1}\big(Y-A(\zeta z)\big).
$$
它在原域内。首项为非零常数乘 $z^{R+e+(R-1)s}w$，因为 $(R,s)=1$。由于 $X,Y$ 的阶互素，故乘一个原坐标单项式可消掉这个阶，取剩余得到 $w$ 的非零常数倍。允许该单项式含负幂。于是轴剩余域就是 $\mathbb C(w)$。
