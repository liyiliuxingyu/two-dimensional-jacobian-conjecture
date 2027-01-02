# 仿射参数块的图上交长

## G2320a　曲面上与图上的余长相同

以 $C'$ 记 $\mathcal E$ 上其余普通分量之并。在有限部分 $t=s(w)$ 是曲面上正则函数，故 $C$ 的约化图投到曲面上是同构。按 [G2061](../axis-defect-20261226/budget49.md) 与 [G2064](../axis-defect-20261226/totals49.md)，记 $\mathcal R$ 为各正规化分量到参数线的有限分歧总阶，$\delta$ 为整个并在曲面上有限点的正规化余长，则
$$
 \begin{aligned}
   W:=\mathcal R+2\delta
      &=\frac{(rv+V)^2-hV^2}{r}-(rv+V)+(m-1)V\\
      &=rv(v-1)+2(v-1)V-mV(V-1).                            \tag{2320}
 \end{aligned}
$$
这里 $\delta$ 包含不同分量之间的交数。因与 $\mathcal A$ 在图上不交，图上 $C$ 与 $C'$ 的总交长为
$$
  \boxed{\quad \tau=nD-W=(p+q-1-rv)v+m V^2-2vV .\quad}       \tag{2320a}
$$
末步使用 $p+q-1=rK+n$ 与 $m=dn+2$。若共有 $l$ 条不可约分量、完备正规化总亏格 $g_C$，还可写 $W=2(v-l+g_C+\delta)$，因为无穷远的 $v$ 个点均无分歧。

## G2320b　一定会遇见别的普通分量

由 G2319，$2rv\le r(a+b)$。又 $2V\le2i$，且 $p+q-1-rv\ge r\max(a,b)+n>2i$。故 $\tau>0$。在有限图的非临界点，每个参数芽只给一条光滑支，所以这些交点都在 $\mathcal D$ 上方。这里计同一 $t$ 的交点，在不同参数相遇的曲面交点未纳入 $\tau$。
