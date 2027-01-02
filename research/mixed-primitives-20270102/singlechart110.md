# 两个首根时以穿孔图线为坐标轴

## G7448a　保留任意短边倍数

从本章起取 [G7425](atone110.md) 的 $R=T=1$，$h=x-1,N=x$，允许任意 $k\ge3$。沿用 $\mu=3k-1$，另记
$$
          n=u-v=1+3a_0,\qquad \beta=n/u,\qquad
           \mu n=3u-1,\qquad kn=u+a_0 .
$$
由 [G7303](../local-quotients-20270102/modulusthree108.md) 有 $\gcd(n,u)=1$。在 $x=\infty$ 处，[G248](../rulings-20261219/orders18.md) 和 [G7411](infinity110.md) 给全部纵根 $y_i=O(x^{-2})$。所以多项式 $S_0=-h^3\bar y$ 次数至多一。

令 $\lambda_1$ 为唯一高重根的正中心极限，$c=-3k\lambda_1\ne0$。由 [G7410](atfinite110.md)，存在 $d\in\mathbb C$ 使 $S_0-\lambda_1=c+dh$。

## G7448b　两个互逆的有理变换

写
$$
         X=1/h,\qquad s=h^3y+c+dh,\qquad
          x=1+X^{-1},\qquad y=X^3(s-c)-dX^2 .
$$
当 $X\ne0$ 时，$s=0$ 正是 [G7425](atone110.md) 的图线。按 $dF\wedge dG=c_* dx\wedge dy$，直接求得
$$
                 dx\wedge dy=-X\,dX\wedge ds .
$$
本节起沿用 $F,G$ 表示同一对函数在不同坐标中的表达式，每次指定自变量。$c_*$ 为原行列式，$c$ 是截面平移量，二者都非零。
