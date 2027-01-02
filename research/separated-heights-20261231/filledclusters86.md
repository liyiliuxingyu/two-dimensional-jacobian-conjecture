# 除中心一外允许任选完整的五条支

## G5560a　给定多重集后的迹

假定 G5556b 的取法存在。由 [G5063](../ramification-traces-20261230/primitiveeven80.md)、[G5064](../ramification-traces-20261230/centercount80.md)，同尺度首根满足 $P(W)=P(1)$，这里重新记
$$
                  P(W)=\sum_{i=0}^4
                \frac{(-1)^i\binom4i}{is-\mu}W^{is-\mu}.
$$
在任一非零首根处，[G5125](../outer-cycles-20261230/innerreview81.md) 的方程 $\Phi(W,1/T)=\eta$ 仍成立。首根为中心时其局部预备因子为五次，因为 $P'$ 在该点有四阶零。取完整五根，对正规化坐标的局部幂级数先作首一因子除法再求和，得到 $1/T,\eta$ 的幂级数。这里 $\eta=(U^\circ-\Psi(T))/T^\rho,\ \rho=3s-\mu$。

## G5560b　为何能补齐最后一个中心

对 $w$ 取迹。除中心一外的同尺度部分为 $Q(T)+O(b^{-20z-1})$，$\deg_T Q\le1$，首项系数是这部分首根按重数之和。有界支不贡献 [G5078](../ramification-traces-20261230/evensimpletrace80.md) 的两次奇幂。故该处的比较仅须将其他首根和改成按重数求和。先消去 $b^{3-4z}$ 的首项，再由 $b^{1-4z}$ 得所选 $\gamma_r$ 之和为零。按 [G4991](../shift-relations-20261230/closechanges79.md)，三条近支或全取或全舍。全取时加入两份轴解，正则函数的迹只增加轴上多项式的两倍。
