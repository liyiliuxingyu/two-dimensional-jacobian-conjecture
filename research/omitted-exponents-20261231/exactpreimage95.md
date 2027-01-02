# 活动片在域塔中取完整逆像

## G6209a　一个有限集引理

设 $X^+\to X$ 为满射，两边都有同一个群 $K$ 的等变作用。另有相容双射 $B^+,B$，分别正规化各自的 $K$ 作用。若 $X$ 有非单点轨道，而且 $B^+$ 在 $X^+$ 的非单点 $K$ 轨道之间传递置换，则
$$
      X^+\setminus\operatorname{Fix}_{X^+}(K)
       =\operatorname{pr}^{-1}\bigl(X\setminus\operatorname{Fix}_{X}(K)\bigr).
$$
右边非空，在 $K$ 与 $B^+$ 下保持，且不能含上层不动点，因为不动点的像仍不动。它至少含一条上层非单点轨道，继而含所有这样的轨道。两包含均已证明。

## G6209b　共同前缀上的等式

在 G6208 取 $K$ 为挖去全部上层穿孔的盘基本群，$B^+,B$ 用同一基点在大 $U$ 圆上走 $p b_i$ 周。两置换正规化各自的盘群，因沿途的穿孔在盘中连续移动且末端恢复其集合。[G6188](../residual-sheets-20261231/suffixtransport94.md) 对 $S$ 给上层活动轨道之间的传递性。由 $i\le j$ 及 [G5490](../separated-heights-20261231/rotations86.md)，下层在所选盘也有分歧高度。故两层活动集 $\mathcal A_i^+,\mathcal A_i$ 满足
$$
            \boxed{\quad\mathcal A_i^+=\operatorname{pr}^{-1}(\mathcal A_i),
                     \qquad a_i^+=k a_i .\quad}
$$
这里 $a_i^+,a_i$ 是活动片数。等式也可用补集表述，任何下层一次盘上方完全分裂成 $k$ 个一次盘。若下层已经没有该前缀的真像，有限集引理右边为空，结论不能照用。
