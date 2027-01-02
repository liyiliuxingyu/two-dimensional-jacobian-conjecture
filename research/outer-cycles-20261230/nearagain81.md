# 何时能把近支补成整组

## G5126a　容许另有一个外侧迹

取任意一组完整的不可约分量。对 $w$ 的迹假定外侧部分为
$$
       Q(T)+O(b^{-4z}),\qquad
              Q\in\mathbb C((T^{-1})),\quad\deg_T Q\le0 ,
$$
外侧部分为空也满足。$Q(T_0)$ 只有偶幂，$Q(T)-Q(T_0)=O(b^{-4z-5})$。有界解同样不影响 $b^{3-4z}$ 与 $b^{1-4z}$ 的奇次系数。

由 [G5078](../ramification-traces-20261230/evensimpletrace80.md)，设 $I$ 是所取近支对应的三次式根子集，$J$ 是其他同尺度首根集。记 $u=1/b$ 和 $\lambda_0=-2A_0\beta/(Na)$。在这两个奇次处，只须计算
$$
   2u\lambda_0w_0^{1-z}
       \left(\sum_{r\in I}(1-r)+\sum_{\alpha\in J}\alpha
                                     -u^2\sum_{r\in I}\gamma_r\right).
$$

## G5126b　按次序消去

两次幂都为负，而总迹在 $\mathbb C[b]$ 中。先得括号的常数项为零，再得 $\sum_{r\in I}\gamma_r=0$。据 [G4991](../shift-relations-20261230/closechanges79.md)，三项各不为零，总和为零，故 $I$ 只能取全部或为空。

取全时可以向这组加入两份轴解，所有多项式迹只增加 $2w_0^k$。从此同尺度部分包含完整的首根簇。此论证稍后还用于两个循环的情形。
