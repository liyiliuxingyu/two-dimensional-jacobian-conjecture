# 余因子与周期互素时的投影

## G1910a　只有第二种分母在指定行被整除

在 G1909b 下设 $P$ 为奇素数，$\gcd(g,P)=1$，并设 $g$ 的每个真因子都至多为 $s$。对 $g$ 的任一正真因子 $n$，变分相等给出
$$
      \sum_{u=1}^{P-1}D_u S_{D+n-gu}
             \left(\frac1{gu}+\frac1{D+n-gu}\right)=0 .        \tag{1910}
$$
因为 $P\nmid n$，有唯一一个 $1\le u_*<P$ 使 $D+n-gu_*=P b$。并且 $\gcd(b,g)=n$，由 $\gcd(n,g)=n$ 及 $P\nmid g$ 即得。将等式乘以 $Pb$ 再模 $P$，得
$$
                          D_{u_*}S_{P b}\in P\mathbb Z[\xi] .
$$

## G1910b　利用两个不同的系数环

令 $z=\xi^P,\ y=\xi^g$。由于 $g$ 与 $P$ 互素，
$$
              \mathbb Z[\xi]=\mathbb Z[z][y],\qquad
                           [\mathbb Q(\xi):\mathbb Q(z)]=P-1 .
$$
所以 $1,y,\ldots,y^{P-2}$ 给出 $\mathbb Z[z]$ 上的自由基。$S_{P b}\in\mathbb Z[z]$。将 $D_{u_*}$ 以此基表示，系数就是 $d_i$ 的一次重排后逐个减去最后一个数。它们不全为零，且绝对值至多为二。因 $P$ 奇，必有一个系数可逆模 $P$。故
$$
                              S_{P b}\in P\mathbb Z[z].
$$
这里是在自由基中分离两个因子，并未在剩余特征下约去任意非零代数数。
