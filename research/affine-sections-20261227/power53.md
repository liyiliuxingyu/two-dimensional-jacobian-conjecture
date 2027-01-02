# 一般两图曲面的单元生成子环

## G2500a　从已有的自由模出发

以下回到 G317 的所有系统，暂不需要 (2490)。取
$$
   A=\mathbb C[X,Y],\qquad R=\mathbb C[\mathcal S],\quad
   B=A[w]\subset R,\qquad K=\operatorname{Frac}(A).
$$
这里环的记号只在本组章节使用。由 G2239，$R$ 在 $A$ 上自由秩 $M$。由 G2246，$w$ 生成整个函数域扩张。记其关于独立变量 $W$ 的首一多项式为 $\mathcal P(X,Y;W)$。它也是乘 $w$ 的特征多项式，因而系数在 $A$。$B$ 是 $A$ 上以 $1,w,\ldots,w^{M-1}$ 为基的自由模。

## G2500b　迹对偶的两个表达式

在共同的分式域内取迹对偶 $U^\vee=\{f:\operatorname{Tr}(f U)\subset A\}$。有
$$
      B^\vee=\frac B{\mathcal P_W(w)},\qquad
      R^\vee=\frac{\mathcal M}{H^n}.                          \tag{2500}
$$
第二式由 G2240–2241 的完美配对，$\mathcal M$ 即正则二形式在 $dL\wedge dw$ 前的系数模。第一式可在分裂域上用插值证明。对次数小于 $M$ 的 $b$，$\operatorname{Tr}(b(w)/\mathcal P_W(w))$ 恰为 $[W^{M-1}]b$。先对乘积模首一式取余，所得矩阵反对角全一，其一侧全零，所以完美。这里先在一般点取迹，再得到环上的等式，允许特殊纤维有重根。
