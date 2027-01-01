# 两条简单轨道不可能同时出现

## G7004a　三次换底的正确面积

取 G7002 的 $e\ge5$，先查 $(4\mid1,1)$。这时 $e\ge7$，$g=3,\ a=B-1$，$gt-a=1$，$gW=B$。以 $P,Q$ 表示图中的两个目标。它们的总次数为 $pB,qB$，因为 $z=wY$ 正好到达分离面，归一高度为 $gW$，且最高纵次仍在。公共齐次底含 $2e$ 个不同非零简单方向和一个四重零方向。

面积为 $-3 w^{B-5}dw\wedge dz$。沿用 [G6864](../simple-directions-20270101/simpleradius103.md) 时，代 $z=\gamma w+\cdots+w^\rho Y$ 后，宽度为 $B-4+\rho=E-3$，其中 $E=B-1+\rho$。在 $1-B<\rho<1$ 仍有 $SE>E-3$。因此同一有限整数平移论证在每个简单方向给 $p$ 条一般 $P$ 根，半径 $O(w^{1-B})$。

## G7004b　中心幂和足够小

由 G7003，
$$
  \theta=\frac{2e}{4S-1},\qquad
  \lambda=a-g-3S\theta=\frac{2e-3\theta}4 .
$$
由 [G6813](../rotating-centers-20270101/innercount102.md)，其余 $4p$ 根为 $O(w^{-\lambda})$，在旋转下不变。首个断点还给权 $(1,-\lambda)$ 下 $P$ 的最高权为 $3k=3p\theta$，由 $P(w,0)=H_\infty+\alpha w^{3k}$ 取得。因 $S\ge e+2$，$0<\theta<1/2$，故 $e\lambda\ge e+4=B-e$。

于是 [G6862](../simple-directions-20270101/mixedcriterion103.md) 取 $n=2e,d=4$ 给 $3k\ge2e$。但 $3p\theta=6pe/(4S-1)<3e/2$，矛盾。若把这行的换底误取为一次，面积和中心权都会不对。
