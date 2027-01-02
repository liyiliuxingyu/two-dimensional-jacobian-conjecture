# 差组合的长度逐项求和

## G6117a　先减掉未投影的基数

由 [G423](../packets-20261220/matrix23.md)，
$$
      I(\Lambda)_{\lambda\mu}=I^*_{\lambda\mu}
                          -\sum_{\theta,\eta}w_{\theta\eta},
$$
其中 $w_{\theta\eta}$ 是这对高度从一到 $\Lambda$ 共用中心的总长度，同一高度比较到自身的长度是 $\Lambda-1$。G6113 的投影给每段额外下界为投影内积乘长度。把右边各长度的系数一抵去，余下只需对投影内积减一求和。于是两条不同所选行的右端交叉项仍为 $I^*_{\lambda\mu}$，因为它们每个正长区间上的活动片不交。

## G6117b　同一行的长度

在 $D_{i-1}<x<D_i$ 的每段，固定一个高度，同一行和它共用该部分的有 $M_i$ 个，包括自身。其他高度即使仍在同一几何中心，只给内积一。故这一段求和为
$$
          n M_i (G_i-1)(D_i-D_{i-1})/n .
$$
最后一段则为 $(\gamma(E)-1)(n(\Lambda-1)-D_r)$。与 G6113 相减后 $\Lambda$ 消去。置
$$
 \mathcal A=(\gamma(E)-1)(1+D_r)
                 -\sum_{i=1}^r (G_i-1)M_i(D_i-D_{i-1}) .
$$
无分裂时置 $r=0,D_r=0$。于是同时有
$$
                        \boxed{\quad \operatorname{diag}(\mathcal A)
                                          \succeq I^* .\quad}
$$
$\mathcal A$ 逐行计算。相减是对整张投影矩阵的计算，单个非对角内积不能独自充当平方下界。
