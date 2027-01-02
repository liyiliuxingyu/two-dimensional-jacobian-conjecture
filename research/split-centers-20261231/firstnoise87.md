# 较早的整数差不会影响这两行

## G5570a　先检查放大的参数

记 $\eta=(U^\circ-\Psi(T))/T^\rho=O(b^{-20z-5})$，见 [G5290](../branch-moments-20261231/evenerror83.md)。非中心单根以及全部选取的任一中心，只要该中心的五条支都在内，令 $\eta=0$ 对 $w^k$ 的误差为 $O(b^{4k-20z-5})$，由 [G5560](../separated-heights-20261231/filledclusters86.md)。有界支替换后也给整数 Laurent 级数，误差 $O(b^{3-20s})$。

第一类若 $\ell_\omega$ 不被五整除，按 [G5067](../ramification-traces-20261230/earlygaps80.md) 本就不能分取。余下令 $\ell_\omega=5d,\ 1\le d\le z$。在 $X=T^{z-d}Z$ 下将固定 $V$ 的方程除以 $T^{\rho-5d}$。由 [G5066](../ramification-traces-20261230/centeredH80.md) 的积分式，所得方程关于 $1/T,Z$ 在各首根处正则。其右端的真实扰动为 $T^{5d}\eta$，次数至多 $-20(z-d)-5$。

## G5570b　逐根反解

五个首根简单，所以 $Z$ 可展开成 $1/T,T^{5d}\eta$ 的幂级数。$w/T$ 只经 $T^{-d}Z$ 依赖 $Z$。因此 $w^k$ 的单支误差次数至多
$$
          4(k-d)-20(z-d)-5
                  =4(k-z)-16(z-d)-5\le4(k-z)-5 .
$$
这比 G5569 所需的精度还低一次。在令 $\eta=0$ 后，各支仍为次数至多 $k$ 的整数 Laurent 级数。所以仅第二类需要单独检查两个投影。这一步允许第一类分取，并未先假定它们全部取整簇。
