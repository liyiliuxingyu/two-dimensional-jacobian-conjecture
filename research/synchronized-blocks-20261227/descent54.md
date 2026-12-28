# 从两种中心推广到任意多项式

## G2692a　带权齐次的有理图

保留 G2687 的 $t,J,k,D,n,E,H$。另取正整数 $a,d$ 和非零多项式 $P(z)$。设非常值有理函数 $Q(z)$ 满足
$$
     z=Z/X^d,\qquad T=X^{-a}P(z),\qquad
              U=T^t,\qquad V=U^2+T^{-t-k}H(Q(z)).
$$
则 $dU\wedge dV=\gamma\,d\log X\wedge dZ$ 且 $\gamma$ 为非零常数，当且仅当
$$
        d=ak,\qquad
        P=A(Q^t-1)^J,\qquad Q'=c A^k,\qquad
                   c=-\gamma/(ta),                           \tag{2692}
$$
其中 $Q,A$ 都为多项式。

## G2692b　必要性与充分性

在 $X,z$ 坐标，左端为
$$
         -ta X^{ak}P^{-k}(H(Q))'\,d\log X\wedge dz .
$$
比较 $X$ 幂即得 $d=ak$ 和 $(H(Q))'=cP^k$。若 $Q$ 在有限处有极点，则多项式 $H$ 复合后的极点阶为原阶的 $n$ 倍，求导又增加一，矛盾。故 $Q$ 为多项式。此时
$$
                 Q'\big((Q^t-1)^J\big)^k=cP^k .
$$
由唯一分解，$(Q^t-1)^J\mid P$。取商为 $A$ 再消去非零因子即得导数式。逆向代入同一外积即可。此等价只针对给定的函数形式，未对实际图作齐次化假设。
