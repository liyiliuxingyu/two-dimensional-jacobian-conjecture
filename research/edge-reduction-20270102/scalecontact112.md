# 正参数时还可按指数的公差检查

## G7585a　对稀疏首式的进一步改进

回到 [G7568](edgesubst112.md)，令 $a_0\ge1$，则 $n=3a_0+1\ge4$，$e=3$。两个首一式的指数都同余于一模 $n$，伸缩与约化保持这一性质。$D^u,A^v$ 的指数都同余于 $3uv$ 模 $n$。因此 [G7584](sharperintegral112.md) 中可能的 $3uv-j$ 为 $n$ 的正倍数，且
$$
                  1\le\frac{3uv-j}{n}\le\frac{3uv-v}n=v\mu .
$$
若 $\ell>v\mu$ 且 $\ell\nmid n$，[G7577](primitivegamma112.md) 仍给 $U$ 整。只用了稀疏关系，并未缩放成连续的指数格点。

## G7585b　这时共同底式已不可能

若 $\bar\gamma=0$，仍得 [G7578](firstintegral112.md) 的三次首一 $H$。取 $K$ 内本原 $n$ 次单位根 $\zeta$，存在性来自 $\ell\nmid n$ 和 $K$ 代数闭。$\bar A(\zeta p)=\zeta\bar A(p)$，且 $3u\equiv1\bmod n$。于是 $\zeta^{-3}H(\zeta p)$ 与 $H(p)$ 均首一且 $u$ 次幂相同，故相等。

$H$ 的每个非零项指数都同余于三模 $n$。因 $n\ge4$，只能 $H=p^3$，违背 [G7575](scaleunit112.md)。这一路径无需再次比较根重数，得到上述较小素数界。它只控制正边，在 $a_0>0$ 时尚不能套用上一卷的六阶矩阵。
