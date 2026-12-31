# 指定高度与其中心的合并

## G5874a　按较近距离作形式展开

置 $Y=X-c_h,\ \delta=v-c_h$，写
$$
  \prod_{j\ne h}(c_h-c_j+Y)^{1-n_j}=\sum_{\ell\ge0}H_\ell Y^\ell .
$$
系数满足
$$
           \deg H_\ell\le M-\sum_{j\ne h}n_jD_{hj}-\ell(r+1).
$$
在 $\delta$ 处代值收敛，因为 $\deg\delta=r$。两个负一次系数之和等于
$$
                        \sum_{k\ge0} H_{n_h+k-1}\delta^k ,
$$
其中负下标取零。若 $n_h=0$ 就是 $\delta\sum H_\ell\delta^\ell$。若 $n_h\ge2$，$Y=\delta$ 贡献 $\delta^{1-n_h}\sum H_\ell\delta^\ell$，$Y=0$ 处展开 $(Y-\delta)^{-1}$ 正好减去其中 $\ell\le n_h-2$ 的项。

## G5874b　误差严格低一次

计入 $b$ 的总系数后，每个非零项的次数上界为
$$
 M-(N-n_h)(r+1)-(n_h+k-1)(r+1)+kr+Nr
                         =R_i+1-N-k .
$$
$k$ 增大时上界趋于负无穷，所以这一合并等式只用形式 Laurent 级数的完备性。由 G5873，所有 $N\ge2$ 的项均低于 $R_i$。而 $N=0$ 即 $P(v)$，由组内和组间的距离次数恰有 $R_i$ 次。因此 $G_i(U,V)$ 的参数次数恰为 $R_i$。
