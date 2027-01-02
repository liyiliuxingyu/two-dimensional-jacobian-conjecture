# 归一差的整性

## G7577a　反设有系数不整

写
$$
          U=\frac{D^u-A^v}{\gamma}\in\mathbb C[p],\qquad
               \mathcal L(U)=p^b D^{u-1}.
$$
由 [G7570](rightdegree112.md)，$\deg U=e(\eta-1)+b+1<em$。若 $U$ 有系数不在 $V$，按 [G7574](valuation112.md) 取全部非零系数的极大代表 $\delta$。则 $U/\delta\in V[p]$ 有一个系数为一，且 $\delta^{-1}\in\mathfrak m$。否则所有系数均在 $V$ 中。

将微分式除以 $\delta$ 再约化，得 $\overline{\mathcal L}(\overline{U/\delta})=0$。该多项式非零且次数小于 $em$，与 [G7576](topunit112.md) 矛盾。

## G7577b　不必对高阶幂级数逐项积分

因此 $U\in V[p]$。其微分式可以直接约化，右侧仍首一，特别 $\bar U\ne0$。同时
$$
                   D^u-A^v=\gamma U
$$
也可以在 $V[p]$ 中约化。若 $\bar\gamma=0$，不仅有 $\bar D^u=\bar A^v$，还保留了 $\bar U$ 的非齐次微分式。仅把原行列式约化为零会丢掉后一条信息。

这个整性论证适用于非离散赋值。只用了有限个系数的比较和最高项的非零，不需要在环中选取最小正赋值。
