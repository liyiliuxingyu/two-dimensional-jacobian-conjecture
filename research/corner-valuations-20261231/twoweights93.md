# 任意目标多项式的两个次数

## G6051a　角点单项式的指数映射

取 $0\ne H\in\mathbb C[U,V]$。先作为独立变量展开
$$
  H^\natural(Z,W)=H(Z^n,Z^{-n}(B(Z)+cW))
                     =\sum a_{rj} Z^r W^j ,
                   \qquad r\in\mathbb Z,\quad j\ge0 .
$$
这是有限和，且非零，因为 $Z^n$ 和 $Z^{-n}(B+cW)$ 代数独立。每个项代回 G6049 的两个变量后有一个首角
$$
                     (hr+j,\ b_0r+j).
$$
其余项在两坐标下均不超过它，至少一坐标严格较小。上述整数映射的行列式是 $L>0$，故不同项首角不同。

## G6051b　正权和两端都取到

对 $\alpha,\beta\ge0,\ \alpha+\beta>0$，取 $X,Y$ 的对应权。则
$$
 \deg_{\alpha,\beta} H(P,Q)
       =\max_{a_{rj}\ne0}
             \big((h\alpha+b_0\beta)r+(\alpha+\beta)j\big).
$$
对正权，达到最高值的所有首角都保留。若一权为零，先按另一权取得最大，再在并列中按原零权的坐标取最大。这个首角不可能由其他项抵消。故结论也含两端。

令 $D_H(\rho)=\max(r+\rho j)$，只对非零系数取最大。所需区间为 $1/h\le\rho\le1/b_0$，两端分别给 $\deg_X H(P,Q)/h$ 和 $\deg_Y H(P,Q)/b_0$。形成本式时允许单个 Laurent 项有负指数。
