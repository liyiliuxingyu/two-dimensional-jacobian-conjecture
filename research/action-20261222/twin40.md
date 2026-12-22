# 两个底值的严格宽度情形

## G1324a　坐标与两个旋转参数

沿 G1323，设 $F=t^2-1$，$u=M=2$，$B=2c=k+1$。本章专取 [G889](../single-20261221/rotation35.md) 的整数 $r_0>0$，即
$$
      d=2L+kr_0,\qquad \delta=\tfrac12+\tfrac{r_0}{2d},
       \qquad \epsilon=2\delta-1=r_0/d,\qquad 1\le L\le c-2 .
$$
由 [G908](../single-20261221/section35.md) 有 $A\ge2$，又 $C\ge1$，故 $c=A+C+1\ge4$。取 $H(t)$ 为两重根中心 $\beta_\pm$ 的一次插值，采用 [G984](../lines-20261221/twoends36.md) 的坐标，写
$$
        \lambda^2=F,\quad x=(z-H)/\lambda,\quad R=(t+1)/\lambda,
        \quad t=\frac{R^2+1}{R^2-1},\quad \lambda=\frac{2R}{R^2-1}.
$$
这里沿用该卷的换元，不采用其中的 $q=2$。两个目标在 $x$ 上首一，次数为 $Bq,Bp$，系数为 $R$ 的 Laurent 多项式，且在 $(x,R)\mapsto(-x,-R)$ 下不变。这由 (905a) 和 G976 直接得到。具体地，$z$ 每次降幂产生的分母由 $\lambda$ 的相应幂抵消，$R=\pm1$ 无极点。

## G1324b　外积

由 $dt/dR=-\lambda^2/R$，$J_{t,z}(U,V)=\kappa F^{-c}$，
$$
          R J_{x,R}(U,V)=\kappa_0 (R-R^{-1})^{2c-3},
                                             \quad\kappa_0\ne0 . \tag{1324}
$$
这一步只要求两端共用一个非零常数。下文 $R$ 为此 Laurent 变量，不是 G1254 的第二源横坐标。
