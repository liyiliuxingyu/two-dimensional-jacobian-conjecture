# 可以向后重复的条件

## G3913a　把目标的次数留在最初一张图

G3912 的缺口可尝试由另一种归纳填补。固定 $Z,X,\omega,x=t-\gamma$ 和 $m=2a+1$，始终只在同一函数域中改变四生成元的写法。此后用 $S$ 简记第四个函数，允许按 [G623](../discriminant-20261220/moves30.md) 两种规则更换参数。$U,V$ 不变，但换图后不再要求 $V$ 仍为二次式。

分别在两个开集使用如下数据。$u$ 为本步底，$v$ 为线上坐标，$P$ 为另一个底。表中 $\sim$ 只指固定一般 $u$ 而 $v\to\infty$ 时的首项。
$$
\begin{array}{c|ccccc}
 &u&v&P&b&P\text{ 的首项}\\ \hline
 W\text{ 图}&W&Q&S&a& W^a Q^m\\
 S\text{ 图}&S&f&W&-2&S^{-2} f^m
\end{array}
$$
这里的 $b$ 是有符号整数，前文的判别式次数仍固定为一。

## G3913b　每一步的假设

要求所有真轴上的 $u$ 都非常值，并写
$$
       \omega=J_u\,du\wedge dv,\quad
       J_u\sim C u^d v^n,\qquad
       m(d+1)=1+b(n+1).                                      \tag{3913}
$$
$n$ 在本组改为 $\deg_v J_u$，不再是中间层次数。$W$ 图有 $n\equiv1\bmod m$，$S$ 图有 $n\equiv a\bmod m$。另要求在该端点 $x\to0$。各图的 $J_u$ 在 $\mathbb C[u,u^{-1},v]$ 内，因为整个倒置开集光滑。

初始的 $W$ 图由 G3896–3897 满足全部条件，$n=N,\ d=ae$。关键是下一步得到严格更小的正整数 $n$，或者能直接确定初始平面。
