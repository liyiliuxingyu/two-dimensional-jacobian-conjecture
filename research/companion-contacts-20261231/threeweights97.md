# 相邻极阶总和恰为三

## G6393a　上界只差一个整数

置 $\gamma_*=\sum_{i\in I_*}\gamma_i$，由 G6389、G6390 和 G6392 得
$$
  0<(D^*)^2=D^2+\sum_{i\in I_*}d_i
             =2-\frac{m_*+\gamma_*}{2},\qquad \gamma_*\ge0 .
$$
所以 $m_*<4$。结合下界，
$$
 \boxed{\quad
   m_*=3,\qquad D^2=-1,\qquad
   (D^*)^2=\frac{1-\gamma_*}{2},\qquad
                    0\le\gamma_*<1 .\quad}
$$
特别 $r(1-\gamma_*)\le2$。这个等式组不需要 $R$ 非一次，不需要有真中间域。

## G6393b　只有三种相邻极阶分配

由 G6388 每个奇点只对应一个相邻下标，各 $m_i$ 为正整数，故至多三个奇点，分配只有 $(3),(2,1),(1,1,1)$。若某相邻点 $m_i=1$，在 G6389 的第 $i$ 行有
$$
                b_i m_i=b_i+\sum_{j\sim i}m_j ,
$$
其中只数例外曲线邻点。故该块只有这一条曲线，反之单条块也必给一。此时 $d_i=1/b_i,\ \gamma_i=1-2/b_i$。

[Lean 源码](BoundaryWeights.lean)与[日志](boundaryweightslean.log)核查分歧指数、总极阶、严格变换自交和单条块等整数或有理数步骤。极小解消、伴随公式、上同调和充足判据仍是几何手证。
