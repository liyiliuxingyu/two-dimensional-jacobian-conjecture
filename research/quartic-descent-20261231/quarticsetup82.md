# 固定四次和六次的首系数

## G5168a　先分清已经去掉的次数

承接 [G5167](../outer-cycles-20261230/nextreview81.md)。考虑 [G4956](../shift-relations-20261230/quadraticagain79.md) 的特殊模型
$$
 \begin{gathered}
 V=A X^2-2D X+G,\qquad U=h X^3+r X^2+kX+l,\\
 V_wU_X-V_XU_w=wX^4-4X^2+16c,\qquad c\ne0 .
 \end{gathered}
$$
两式都在原来的交环中。在本卷开头取 $\deg A=4,\ \deg h=6$，即 $j=2$。由 [G5150](../outer-cycles-20261230/quarticreduce81.md) 缩放后可设
$$
 \begin{aligned}
 A&=w C,\qquad C=1+15w+72w^2+144w^3,\\
 h&=w+60w^2+768w^3+4608w^4+13824w^5+18432w^6.
 \end{aligned}
$$
保留 $3A'h-2Ah'=w$。只需在特征零代数闭域排除这些式子。

## G5168b　目标和次数表

由 [G4957](../shift-relations-20261230/centerreview79.md)、[G4958](../shift-relations-20261230/centernormal79.md) 与 [G4966](../shift-relations-20261230/thirddivdiff79.md)，记 $B=D/A,\ F=G-D^2/A$，$p=k+2rB+3hB^2$。归一后有
$$
  z=\deg_\infty B\ge1,\quad \deg_\infty p=2z+2,\quad
     \deg_\infty F'=2z-1,\qquad z\ne6 .
$$
$z=1$ 已由 [G5153](../outer-cycles-20261230/cellcertificate81.md) 与 [G5155](../outer-cycles-20261230/unshiftrem81.md) 两种方法排除。$z=2$ 违反 [G4962](../shift-relations-20261230/smallcubic79.md) 的 $2+2z-3j\ne0$。本组将排除 $z=3,4$，同时给出任意允许 $z$ 下的必要多项式系统。
