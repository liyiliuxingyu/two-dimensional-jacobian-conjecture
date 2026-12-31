# 消去中心多项式的最高系数

## G5169a　保留两项尺度参数

按 [G4958](../shift-relations-20261230/centernormal79.md)，$D=w^2(C'R-CR'/2)$，$\deg R=z$。令原先的首系数为 $\sigma\ne0$。在原式中把 $X$ 换成 $\sigma X$，把 $V,U$ 分别除以 $\sigma^2,\sigma^3$。新式的系数仍用原名。行列式右侧成为
$$
      wX^4-4L X^2+16cL^2,\qquad L=\sigma^{-2}\ne0.
$$
$A,h$ 不变。$D,r$ 除以 $\sigma$，$G,k$ 除以 $\sigma^2$，$l$ 除以 $\sigma^3$。所以新 $R$ 首一。此步只在代数必要条件中使用，未要求换元后仍在原交环内。

## G5169b　由中心确定前两项

写
$$
 \begin{aligned}
     R&=w^z+\sum_{i=0}^{z-1}r_i w^i,\qquad T=C'R-CR'/2,\\
     D&=w^2T,\qquad B=wT/C,\qquad r=(w^2R-3hD)/A .
 \end{aligned}
$$
$r_i$ 是 $R$ 的系数，区别于 $U$ 的二次项 $r$。对 $A$ 的非零根 $\alpha$，有 $3C'(\alpha)h(\alpha)=1$。故 $C$ 整除 $R-3hT$。因 $C(0)=1$ 且各非零根都是单根，$r$ 确为多项式。直接求导或按 [G4957](../shift-relations-20261230/centerreview79.md) 反代，可得行列式三次系数为零。

于是 $B\sim\beta w^z,\ \beta=3-z/2\ne0$。另有 $\deg r\le z+6$，由 $p$ 的定义 $\deg k\le 2z+6$。
