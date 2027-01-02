# 在例外指数取一次幂和

## G5256a　补齐轴后用全部首根

在 G5255 剩下的情形中，加入两份轴解，每个 $w^k$ 的迹只增加 $2w_0^k$。令 $\mathcal S_k$ 是全部 $4s$ 个首根按重数的 $k$ 次幂和。由 G5254 的倒序式和形式对数，
$$
     \mathcal S_n=-n[x^n]\log\left(1-nP(1)x^n+
                               \sum_{i=1}^4 b_i x^{is}\right)
                   = n^2 P(1)\ne0 .
$$
因为 $n<2s$ 且 $n\ne s$，正的 $s$ 倍数之和不能等于 $n$。此前 [G5157](../outer-cycles-20261230/shortproduct81.md) 所遇的额外指数，在已知全取后恰好给出非零项。

## G5256b　重数五处只取整簇

取 $k=n$。由 [G5125](../outer-cycles-20261230/innerreview81.md)，用 $\Psi(T)$ 替换 $U^\circ$ 时，同尺度根在非零首根附近有整簇幂和的展开，故加轴后的总迹为
$$
          P_n(b)=Q_n(T)+O(b^{4n-20z-5}),\quad
          Q_n(T)=\mathcal S_n T^n+\text{更低次项}.
$$
有界支也只贡献整数 Laurent 级数和 $O(b^{3-20s})$，不影响最高项。这里 $P_n\in\mathbb C[b]$，$Q_n\in\mathbb C((T^{-1}))$。由 G5252，$n\le3z$，故误差不超过 $O(b^{-8z-5})$。下一章逐项检查这个精度足够。
