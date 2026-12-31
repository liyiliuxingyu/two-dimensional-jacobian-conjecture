# 回到没有外侧解的分量

## G5245a　先限定中心的数目

另取 [G4956](../shift-relations-20261230/quadraticagain79.md) 的实际偶次模型，沿用 [G5124](../outer-cycles-20261230/outergoal81.md) 的 $s=j+z,\ \mu=5j-2,\ \rho=3s-\mu,\ N=2s$。假设 $\gcd(s,\mu)=1$，暂不要求 $z\ge j-1$。若有一个不含外侧解的分量，则按 [G5125](../outer-cycles-20261230/innerreview81.md)、[G5126](../outer-cycles-20261230/nearagain81.md)，中心一的三个普通近支全取或全不取。全取时加入两份轴解。补齐后，所选同尺度首根多重集记为 $J$，每个簇取完整的重数。以下推论依赖这一补齐和相应形式反解。

对 $1\le k\le m=\min(3z,s-1)$，记补齐后全部所选 $w^k$ 的迹为 $P_k(b)$，包括所选有界支。整性和加入的 $2w_0^k$ 都保证这是多项式。由 [G5127](../outer-cycles-20261230/powersagain81.md) 的逐项误差，
$$
 P_k(b)=Q_k(T)+O(b^{4k-20z-5}),\qquad \deg_T Q_k\le k .
$$

## G5245b　整个多项式都是常数

假设 $Q_k$ 有正次首项 $T^r$ 的非零倍数。此时 $r\le k\le3z$ 且 $r<s$，误差至多 $O(b^{-8z-5})$。按 [G5080](../ramification-traces-20261230/slotsquadratic80.md) 的分部比较，$r\le z$ 时第一部分矛盾。$r>z$ 时第三部分的候选次数 $4r-12z-3$ 为负且高于误差，故须 $\binom{r/s}{3}=0$，与 $0<r/s<1$ 矛盾。这次只需 $r\le3z$，无需 $N-1\le3z$。

所以 $P_k$ 有界，必为常数 $c_k$。后面要利用恒等式 $P_k=c_k$，仅知道最高次消失还不够。
