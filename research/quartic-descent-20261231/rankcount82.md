# 所有截断长度下的秩

## G5218a　按列的顺序读出新方向

令 $t\ge1,\ m\ge j+t$。在 G5216 相同的目标空间中考察
$$
        (k,q)\longmapsto\mathcal L(k)+3h q,\qquad
                 \deg k\le m,\quad \deg q<t .
$$
按次数递增加入 $3hw^i$。第 $i$ 列被此前各列和 $\mathcal L$ 的像张成，当且仅当有一个 G5217 的齐次解使 $\deg q=i,\ \deg k\le m$。因为可以将该 $q$ 首一化，而任一列依赖也给出这样的 $q$。

故恰在 $0\le i<2j-2$ 以及 $i=5j-3$ 时增加维数，只取 $i<t$ 的部分。所需 $k$ 的次数界均由 $j+1+i\le m$ 保证。

## G5218b　秩和核维数

用 $\mathbf1$ 表示条件成立时取一的指标，有
$$
\begin{aligned}
 \operatorname{rank}&=m+1+\min(t,2j-2)+\mathbf1_{t\ge5j-2},\\
 \dim\ker&=\max(0,t-2j+2)-\mathbf1_{t\ge5j-2}.
\end{aligned}
$$
代入 $j=2,\ t=2z,\ m=2z+6$ 恢复 G5171。[RankWindow.lean](RankWindow.lean) 的 rowCriterion、degreesOfRelations 和 boundedRelations 验证了对应的多项式像与带次数界的关系。文件用 $hq$，对应正文的 $3hq$，非零常数缩放不改变次数。秩的计数由本章给出。

同一文件的 rootIdentity、extraOption 核对 G5215a 的两分支。见 [17 条公理输出](rankwindowlean.log)。
