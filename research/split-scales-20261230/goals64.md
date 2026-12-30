# 取消三片条件的第一步

## G3771a　只用次数与目标次数比

从本章起重新取任意非平凡中间域，记为 $M_{\rm fld}$。目标仍按[G3568](../pencil-monodromy-20261229/nonabelian62.md)约化，$p>q>1$ 互素。第一项目标是反驳
$$
                         1<n=[M_{\rm fld}:F]<2p .            \tag{3771}
$$
不假定真轴上横截指数二，也不假定 $Z$ 光滑。由[G3653](../intermediate-orbits-20261229/generalchart63.md)，记任一盘外轨道的底圈长 $r$、内层次数 $g$、重数 $m$，则该轨道有
$$
                    r d_0\ \text{片},\qquad d_0=pqm/g .
$$
若 $g\mid q$，则 $d_0\ge p$。若 $g\mid p,\ g\mid qm-1$，则 $qm\ge g+1$，所以 $d_0>p$。$g=1$ 可用第一项。

## G3771b　只剩一条盘外轨道

因此 (3771) 迫使盘外传递且底圈平凡。由[G3650](../intermediate-orbits-20261229/orbits63.md)，盘边在此轨道非平凡。由[G3654](../intermediate-orbits-20261229/translations63.md)或[G3672](../intermediate-orbits-20261229/slicebudget63.md)，一般 $V$ 纤维在无穷有 $\lceil n/p\rceil\le2$ 个补点。

接下来重建 G3761 至 G3769 所需的坐标。上一条路线从仿射底和高重根逐步找终式。这次直接从盘外实际逆支恢复一个终式，并用局部的圆柱开集代替对全部特殊底值的分析。因此还可独立检查对[G241](../rulings-20261219/ruling18.md)的依赖。
