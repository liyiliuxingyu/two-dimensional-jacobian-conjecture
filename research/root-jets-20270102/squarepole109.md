# 插值截面在三个区域的行为

## G7375a　有限处的两个目标

将 [G7373](rationaldata109.md) 和 [G7374](interpolating109.md) 用于 [G7368](adjacentvalues109.md)、[G7370](lowexception109.md)、[G7371](linearnumerator109.md)，假定 $R>2D+2$。按 [G7329](othermean109.md) 取 $t=h^3 y+S_0$，记换元后的两个目标为 $\widetilde F,\widetilde G$。对截面 $t=L(x)$，任一根 $c$ 满足 $L(x)-\lambda_c=O(x-c)$。正中心的 $t$ 坐标也与 $\lambda_c$ 相差整幂的一阶余项，因为其中心分母是一。正盘尺度 $\beta=1-v/u$ 介于零和一，所以截面落在盘内。

按 [G7303](../local-quotients-20270102/modulusthree108.md) 的末组高度，$F,G$ 在该盘上的极指数分别是一和 $v/u$。先在自由的盘坐标中求导，$\widetilde G_t$ 的极指数至多 $v/u+\beta=1$。代入有理截面后各指数只能降低，且实际阶为整数。故 $\widetilde G(x,L)$ 在这些根处无极点，另两项至多简单极点。其他有限点因 $h$ 非零而正则。

## G7375b　无穷处

按 [G7329](othermean109.md) 的无穷盘，$y$ 的共同前缀与所用均值之差为 $O(x^{D-3R})$，且 $L/h^3$ 也是这个量级。因此在截面上两个目标在无穷处有界。尤其 $\widetilde G(x,L)$ 在整个射影直线上正则，必为常数。由有限处的极点界可写
$$
               \widetilde F(x,L)=A/h,\qquad
               \widetilde G_t(x,L)=M/h,
$$
其中 $A,M$ 为多项式。以上重新用较小目标的均值作检验，与 [G7312](../local-quotients-20270102/globalsection108.md) 所用的均值无需先证明相等。
