# 在同一个积分多项式上加一次整幂

## G2688a　候选模型的公式

分别取 $\epsilon=1$ 或 $0$，令
$$
 \begin{aligned}
     z&=Z/X^k,\qquad Q(z)=\epsilon+z^R,\qquad
                      P(z)=z(Q(z)^t-1)^J,\\
     T&=X^{-1}P(z),\qquad
                U=T^t,\qquad W=T^{-k}H(Q(z)).
 \end{aligned}
$$
因为
$$
                     (H(Q))'=R P(z)^k ,
$$
按 $X,z$ 直接求外积得到
$$
             dU\wedge dV=-t R X^k\,d\log X\wedge dz
                          =-t R\,d\log X\wedge dZ .
$$
$P$ 首一，次数 $K=1+tJR$。故 $U$ 的首部为 $X^{-L_0}Z^m$，且
$$
             L_0=t(1+kK)=t R n,\qquad
                m=tK=Jt^2+nt=m_s+nt .
$$

## G2688b　在大参数下确实有覆盖

固定 $U=S$ 及 $T^t=S$，以 $z$ 为参数，令 $X=P(z)/T,\ Z=X^k z$。把 $P$ 的零点按各个 $z$ 分别补入。对固定小半径 $|W|\le C$，得到多项式 $H(Q(z))$ 在半径 $C|T|^k$ 的盘上的覆盖。取 $|S|$ 充分大，它包含所有有限分歧值，边界给整轮换，因而连通。对指定模型选 $\mathcal T^J=T$，同样有 $H(u)$ 的盘覆盖，两者按 $u=Q(z)$ 对应，次数 $l=R$。

这些盘确在相应的局部范围内。例如 $|z|=O(|T|^{k/(nR)})$，故 $X=O(|T|^{-1/(nR)})$。在边界 $Z$ 与 $W$ 之比趋于固定非零常数，在内部再用最大模原理。
