# 按纵次逐层筛去不可能的首系数

## G7074a　给每个纵次一个整数测试

对 $0\le D_0\le tB$ 整数，记
$$
          N_c(D_0,t)=\left\lceil D_0\eta_c-t\bar E_c\right\rceil,\qquad
           J(D_0,t)=\max\left(0,1-\sum_c N_c(D_0,t)\right).
$$
G7072 给出纵次恰为 $D_0$ 的首系数所在空间的维数上界 $J(D_0,t)$。因为在底直线上除以所有有限点的 $(x-c)^{N_c}$ 之后，余下为多项式，次数至多 $-\sum_c N_c$，其中已含无穷处。若上界为负，首系数就只能为零。

## G7074b　过滤和生成性

记 $V_{\le D_0}$ 为 $\mathcal V_t$ 中纵次不超过 $D_0$ 的子空间，令 $V_{\le-1}=0$。取系数给出
$$
       \dim V_{\le D_0}-\dim V_{\le D_0-1}\le J(D_0,t).
$$
在 $D_0=0$ 只需取一，因为纯底元素是常数。若用 [G6911](../simple-directions-20270101/anyaux103.md) 的生成条件，给定 $u$，把 $1\le D_0\le tB$ 且 $\gcd(uB,D_0)\nmid B$ 的次数称为未判定次数。若
$$
           \dim\mathcal V_t>1+\sum_{\text{未判定 }D_0}J(D_0,t),
$$
必有一个实际纵次通过生成检验。即使未判定次数也可能生成，这一筛选只用充分条件。
