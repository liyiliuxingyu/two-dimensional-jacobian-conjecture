# 首系数与加权常数项

## G1326a　不要求两个端点对称

中心化给 $T_1=B H/\lambda=a(R+\eta/R)$，其中
$$
              a=B\beta_+/2,\quad \eta=-\beta_-/\beta_+,\quad
                           \eta^{2c-3}=1 .
$$
最后一步由 [G906](../single-20261221/scale35.md) 和 $F'(\pm1)=\pm2$。以 $x\mapsto ax$ 并将 $U,V$ 除以相应首系数归一化，(1324) 只改变常数因子。于是按 G1325 有
$$
       T=x^B\{C(x^{-2})+Z/x+O(x^{-2B})\},\quad
       Z=R+\eta/R,\quad C(T_0)=1+\sum_{j=1}^{B-1}c_j T_0^j .
                                                               \tag{1326}
$$
特别 $c_{B-1}=0$。这里的 $C$ 是系数多项式，不是终点的整数。

## G1326b　混合留数

令 $D=(R-R^{-1})^{2c-3}$，$[R^0]$ 表示 Laurent 常数项。对一切整数 $m\ge1$ 有
$$
                        [R^0] D[x^{-1}]T^{m/B}=0 .           \tag{1326a}
$$
证明如下。在 $x=\infty$ 取 $Y=U^{1/(Bq)}$，则 $x=x(Y,R)$ 在 $Y$ 的 Laurent 展开各系数都是 $R$ 的 Laurent 多项式。固定 $Y$，有
$$
             (Bq)Y^{Bq-1} R\,\partial_R V
                                =\kappa_0 D\,\partial_Y x .
$$
左边的 $R$ 常数项为零，故 $[R^0]D x(Y,R)$ 不依赖 $Y$。又 $[x^{-1}]Y^m=[Y^{-1}]Y^m\partial_Y x=-m[Y^{-m}]x$，得到 (1326a)。此式直接来自常雅可比，无须假定 $V$ 是 $U$ 的函数。
