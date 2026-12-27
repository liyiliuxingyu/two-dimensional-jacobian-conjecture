# 三次低项永远不能取满

## G767a　单位半径也不例外

回到特征零，所有 $R$ 都满足
$$
                       |\mu|<1,\qquad H>\sqrt2 R^{3/4}.      \tag{767}
$$
若 $|\alpha|<1$，已由 (766a) 证明。否则 $|\alpha|=1$，重选 $\rho^2=\tau/2$ 使 $\alpha=1$，此时 $R\le1$。在剩余域记 $\sigma=\bar\tau$，则 $\lambda=C\sigma,\ \mu=\sigma$。由 (766a)，
$$
                 (1+C O/z)(I+\sigma z^2)=O^2.
$$
若 $C\ne0$，因 $O/z$ 常数项为零，第一因子与 $O$ 互素，迫使 $O=0$。得到 $I=\sigma z^2$，再取 (766) 偶次部分得 $\sigma^2z^4=0$。若 $C=0$，则 $I=\sigma z^2+O^2$，偶次部分给 $\sigma^2z^4+O^4+z E O=0$。因 $z^2\mid E,\ z^3\mid O$，同样得 $\sigma=0$。这既证明 (767)，也复核 G582。

## G767b　混合项若在常数尺度取满

若 $|\lambda|=|C|=1$，则 $|\alpha|<1$，否则由上节 $R<1$ 会有 $|\lambda|<1$。故此时 $R>1$。在剩余域中
$$
                 I^2=(CI+\lambda z^2)A,\qquad A(0)=C\ne0.
$$
令 $P=CI+\lambda z^2$，显然 $P\ne0$，且 $P\mid z^4$。因 $I$ 为偶次且 $z^2\mid I$，故 $P$ 是 $z^2$ 或 $z^4$ 的非零常数倍。前者使 $I$ 也是 $z^2$ 的倍数且次数至多二，与 $A(0)\ne0$ 冲突。后者代入得
$$
           P=u z^4,\qquad A=C^{-2}(\lambda^2/u+u z^4),\qquad
                    u=\lambda^2/C^3 .                       \tag{767a}
$$
若仅有 $|\lambda|=1$、$|C|<1$，则约化式为 $I^2=\lambda z^2 A$，故约化 $A$ 中每个非零下标模四余二，允许 $A=0$。
