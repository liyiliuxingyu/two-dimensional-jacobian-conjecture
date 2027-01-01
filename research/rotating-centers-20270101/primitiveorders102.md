# 先从两个消失阶中剥离参数覆盖

## G6791a　使用本原参数

令 $\Gamma$ 为 G6789 的不可约像曲线，$\gamma$ 为 $Y=0$ 所定的解析支。取该支本原参数 $\xi$，写 $X=X_*(\xi), Z=Z_*(\xi)$，并令
$$
       d=\operatorname{ord} X_*,\quad n=\operatorname{ord} Z_*,
             \quad l=\operatorname{ord}_{Y=0}\xi(Y).
$$
这里 $d$ 是本原像支上的阶，不是 G6778 的 $d_c$。则 $D_-=ld,\ E_-=ln$。由 G6790，$d,n\ge2$。$Y$ 到像的正规化先经过 $Y^r$，因为两个参数多项式都如此分解，所以 $r\mid l$。

## G6791b　原旋转的约束

由 $e\mid D_-$，$E_-\equiv1\bmod e$，
$$
      \gcd(e,l)=\gcd(e,n)=1,\qquad
               e\mid d,\qquad \frac nd>\frac qp .
$$
这些条件没有先假定 $\gcd(d,n)=1$，一个有后继特征指数的奇异支可能有非互素首阶。若分支总参数次数为 $p k^*,q k^*$，则 $d\le p k^*, n\le q k^*$。因比值严格，必有 $d<p k^*$。这里的总参数取像的仿射正规化坐标，其存在亦可从 $Y$ 多项式参数得到。
