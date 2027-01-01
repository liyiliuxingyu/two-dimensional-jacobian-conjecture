# 把应消去的系数写成一个映射

## G7190a　恢复整数三角形

取 $w=\sigma^{-rs}$，用 $y=b_i+w^\rho Y$ 展开。在 G7189b 的区间中令 $n=s(a+rj\rho)$，则
$$
        1\le n\le kZ,\qquad Zj<nN,\qquad nN\equiv Zj\pmod s .
$$
因为 $sr\rho=sr+Sg_0 Z$ 且 $Sg_0 N\equiv1\bmod s$。反向由 $(N,s)=1$ 得 $a=n/s-rj\rho$ 为整数，故这是双射，系数位置就是 $\sigma^{-n}Y^j$。各组选择一个共轭代表即可。

## G7190b　对整个全局空间取系数

记所有这类位置的直和为 $J_k$，$C(k)=\dim J_k=\sum_O C_O(k)$。对 $\mathcal W_k$ 读取这些系数，定义 $\Phi_k:\mathcal W_k\to J_k$。对 $\mathcal W_k^-$ 的限制记为 $\Phi_k^-$。有
$$
             \ker\Phi_k=\mathcal U_k,\qquad
             \ker\Phi_k^-=\mathcal U_k^- .
$$
确实在新盘上 $Y=\sigma^{Z/N}T$，正极指数恰对应所列位置。$j\ge kN$ 的项不可能贡献，因为 $n\le kZ$。零高度组条件不变。

这直接复核 [G7148](../graded-sections-20270101/straightweights106.md) 要消去的清单。相关系数属于同一张线性映射的坐标，不必预设全局独立可取。
