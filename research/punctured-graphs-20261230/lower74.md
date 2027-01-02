# 负指数的极限

## G4593a　深层的单位权容许更大的负指数

记 $U_j=P_jh_j/\mu_j$。对 $j+1<i$ 有 $U_{j+1}>U_j$。确实由 $\mu_j/h_j=1/h_j-\sigma_j$ 及 $\sigma_{j+1}=\pi\sigma_j-1$，该比较等价于
$$
                  \pi/h_j>1+1/h_{j+1}.
$$
左边至少为 $2\pi/(\pi+1)$，右边至多为 $1+2/(\pi-1)$。交叉相乘只需 $\pi^2-4\pi-1>0$，从 $\pi=5$ 起成立。

这个比较同时涵盖两种斜率以及相邻数码的四种奇偶组合。分别对 $\mu_j$ 取独立粗界会丢失相邻斜率之间的关系。

## G4593b　先扣掉前面各层的最低权

由 G4592，
$$
 \begin{aligned}
  -r&\le\sum_{j\le k} U_j b_j\\
    &\le\sum_{j<k}U_j\mu_j+
                  U_k\Big(\sum_{j\le k} b_j-\sum_{j<k}\mu_j\Big)\\
    &<\sum_{j<k}P_j h_j+U_k\sum_{j=k}^{i-1}\mu_j
                   \le S .
 \end{aligned}
$$
第二行只把各层超出最低要求的部分用 $U_k$ 估计。严格不等式来自总权小于 $a$。所以每个保留项的指数 $r>-S$。
