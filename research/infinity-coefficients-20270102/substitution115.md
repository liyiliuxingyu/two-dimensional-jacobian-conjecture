# 全部横次列的显式表示

## G7819a　压缩变量如何变化

沿 [G7818](equivalence115.md)，有 $kn-u=a$ 和 $nm-3u=-1$，因此
$$
           (Xh)^n\sigma^u=X^n s^u(1-s)^a B^{-1}.
$$
把 [G7812](homogeneous115.md) 的基准解与换元复合，记为 $\widehat F,\widehat G$。它们在 $X=0$ 都限制为零，雅可比等于 $\lambda X$，且全部支撑和首式保持。以下 $\phi_j,\psi_j$ 按 $T$ 的升幂编号。

## G7819b　两个目标逐项写出

展开即得
$$
 \begin{aligned}
 \widehat F&=\sum_{j=0}^m \phi_j X^{1+nj}s^{uj}
                       (1-s)^{k+aj} B^{m-j},\\
 \widehat G&=\sum_{j=0}^b \psi_j X^{1+nj}s^{1+uj}
                       (1-s)^{k-1+aj} B^{b-j}.
 \end{aligned}
$$
两个末项都不含 $B$，它们正是 [G7808](setup115.md) 的几何最高列。其他每个横次至多收到一个求和项。此处的有限和只表示对 $X$ 终止，随 $s$ 变化的系数仍是代数幂级数。
