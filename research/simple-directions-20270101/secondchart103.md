# 两组非零轨道的全部根

## G6865a　在同一底图计算

现在取 [G6842](../rotating-centers-20270101/nextfamilies102.md) 第二行，$e\ge3$ 为奇数，$B=2e+2$。由 [G6844](../rotating-centers-20270101/enlargedorbit102.md) 和 G6856，唯一纵首系数根移至零以后可用
$$
          w=1/x,\qquad z=x^{B-1}(y-\beta(x)).
$$
写 $P=U,Q=V$ 在此图的表达式。$A=B(B-1)$，故关于 $z$ 的最高系数为常数。分离尺度的变量正是 $z/w$，两个总次数为 $pB,qB$，公共底为 $z^2(z^{2e}+b w^{2e})$，$b\ne0$。面积为 $-w^{B-3}dw\wedge dz$。

这里 $d=2,\ n=2e$。每个不同非零方向由 G6864 给 $p$ 个根，半径 $w^{1-B}$，且 $Q$ 在每个相应圆盘有界。无需知道这 $2e$ 个方向在目标正规化中如何标记。

## G6865b　中心的内尺度

由 [G6813](../rotating-centers-20270101/innercount102.md) 和 $j=2$，
$$
      \theta=\frac{2e}{2(p+q)-1},\qquad k=p\theta,\qquad
      \lambda=B-2-(p+q)\theta=e-\theta/2 .
$$
代 $z=w^{-\lambda}Y$，$P,Q$ 的最高权分别为 $k,q\theta$。余下 $2p$ 个根均为 $O(w^{-\lambda})$。这是全部根，因为非零方向已计 $2ep$ 个，且中心首个断点的所有根均单纯。$P(w,0)=H_\infty+\alpha w^k$，$\alpha\ne0$。
