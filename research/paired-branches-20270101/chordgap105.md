# 用一条整端点线段表示剩余亏格

## G7085a　两个向上取整的差

固定一条正轨道。由 G7084，直线 $V(j)=j A_*/N$ 在零和 $N$ 的端点都是整数，且均不高于 G7081 的上凸壳。因此 $V(j)\le U(j)$。同 G7081 对单一线段求和，得
$$
       N+2\sum_{j=1}^{N-1}(j\lambda_*-\lceil V(j)\rceil)
                       =(N-1)Z/s+\gcd(N,Z).
$$
于是令 $c_O^*=\sum_{j=1}^{N-1}(\lceil U(j)\rceil-\lceil V(j)\rceil)$，这是非负整数。由 G7082 与 G7084，
$$
                       g_P\le\Delta/g_0+\sum_O c_O^* .
$$
求和只使用两个明确的折线，不需要先分解 $P$ 的一般纤维。

## G7085b　哪两个参数能排除全部间隙

若 $N=1$，求和为空。若 $Z=1$，对 $1\le j<N$，
$$
                     0<j\lambda_*-V(j)=j/(sN)<1/s .
$$
$\lambda_*$ 的分母为 $s$，故若 $j\lambda_*$ 非整数，$V(j)$ 严格大于其向下取整。若 $j\lambda_*$ 为整数，$V(j)$ 距它仍小于一。因此 $\lceil V(j)\rceil=\lceil j\lambda_*\rceil=\lceil U(j)\rceil$。两种参数条件都给 $c_O^*=0$。
