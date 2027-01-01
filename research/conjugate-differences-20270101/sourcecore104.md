# 分裂路径上最接近的若干单位

## G6952a　一个确定的超额

在一个有超额的高重根上，固定一个 $p_\alpha>E_i$ 的组 $i$。由 [G6898](../simple-directions-20270101/projectpart103.md) 有另一组 $j$ 满足
$$
       E_j-(d_{ij}-\rho_j)\ge p_\alpha>E_i .
$$
令 $\delta_i=d_{ij}-\rho_j>0$，$M_i$ 表示此次分开后走向 $j$ 的子组质量，质量用根数除以 $u$ 计。由 [G6920](../simple-directions-20270101/splitcomparison103.md)，
$$
        (S-1)(E_j-E_i)\le(M_i-1)\delta_i .
$$
因 $E_j-E_i>\delta_i$，有 $M_i>S$，即 $M_i\ge K$。

## G6952b　按距离排列重数

把每个末组 $b$ 重复 $m_b$ 次，共有 $B$ 个单位。定义 $\delta_b=d_{bj}-\rho_j$，给 $j$ 自身的单位赋值零。按 $\delta_b$ 递增排列，等距时可任意排序。对任何 $b\ne j$，$\delta$ 值严格小于 $\delta_b$ 的单位总数就是 $M_b$。同一处分成多支时，所有不去 $j$ 的部分同距，故需要严格小于。

取排在最前的 $K$ 个单位为 $Q$。每个 $b\in Q$ 都有 $\delta_b<\delta_i$。若其中某个 $E_b<p_\alpha$，则 $E_j-\delta_b> E_b$，依 G6952a 会有 $M_b\ge K$，与其排位矛盾。因此
$$
                      E_b\ge p_\alpha\qquad (b\in Q).
$$
当末组重数跨过截点时，$Q$ 只取其中一部分。它是计数工具，不要求形成几何上封闭的子覆盖。
