# 有界支不能任意选择

## G5292a　带权的前一半幂和

假设一个分量没有外侧支。在 G5291b 的范围内，用 $I$ 表示所取有界支的极限 $\alpha$ 构成的集合。依 [G5071](../ramification-traces-20261230/boundedroots80.md)，它们来自
$$
                E_0(w)=(h^2-R_0^2 A^3)/w^2
$$
的 $j$ 个互异非零根。由 G5278，$w^kX$ 的迹在替换后来自有界支的唯一可能正次幂是 $T^s$，其系数为
$$
                 R_0\nu\sum_{\alpha\in I}\alpha^k A(\alpha)/h(\alpha).
$$
同尺度支次数至多 $z+k<s$。因此 G5289 迫使上述系数对 $1\le k\le j/2$ 均为零。

## G5292b　也对互补集合取和

由 $(h^2/A^3)'=-wh/A^4$，在每个非零根处
$$
     \alpha^2 E_0'(\alpha)=-\alpha h(\alpha)/A(\alpha),\qquad
        \alpha^k A(\alpha)/h(\alpha)
                          =-\alpha^{k-1}/E_0'(\alpha).
$$
对次数至多 $j-1$ 的多项式 $f$，Lagrange 插值的最高项给
$$
    \sum_{E_0(\alpha)=0}\frac{f(\alpha)}{E_0'(\alpha)}
              =\frac{[w^{j-1}]f}{[w^j]E_0}.
$$
故 $I$ 和其补集上前 $j/2$ 行都为零。若两者非空，选根数较少的一组，设有 $r\le j/2$ 个根。取前 $r$ 行就得到一个可逆的 Vandermonde 矩阵乘非零权重向量为零，矛盾。因而有界支只能全取或全舍。
