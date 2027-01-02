# 任意下标的阶乘下边

## G4457a　沿倒序编号

以后取 $C=1/2+\epsilon,\ \epsilon=0,1$，$n=2M+\epsilon$，素数 $\pi\ge5$。沿用 G4450，$u$ 为单位。首一多项式 $P_u$ 按 $Z$ 的降幂编号，由 [G4434](../coordinate-support-20261230/reciprocal72.md) 得到
$$
  P_u=\sum_{k=0}^M r_k Z^{M-k},\qquad
  r_k=\frac{n!}{k!(n-2k)!4^k}
          \prod_{j=M-k}^{M-1}(u+\tau j)^{-1}.
$$
分母中的单位不影响阶。求点集 $(k,\nu(r_k))$ 的下凸包，等价于对实参数 $\sigma$，求
$$
                     \min_{0\le k\le M}(\nu(r_k)-\sigma k).
$$
有两个不同的最低下标时，$\sigma$ 正是相应下边的斜率。此处 $\sigma$ 也等于给 $Z$ 赋的权，因为改变为 $M-k$ 次幂只增加共同的 $M\sigma$。

## G4457b　化为数位代价

记 $P_i=\pi^i,\ D_i=(P_i-1)/(\pi-1)$，$s_\pi$ 为数位和。置
$$
               y=n-2k,\qquad z=(\pi-1)\sigma-1 .
$$
这里 $z$ 临时改记实参数。由阶乘的素因子计数，
$$
 (\pi-1)(\nu(r_k)-\sigma k)
           =s_\pi(k)+s_\pi(y)-s_\pi(n)-zk .
$$
以下只用有限整数的进位分解，不用选根或取代数闭包上的赋值。
