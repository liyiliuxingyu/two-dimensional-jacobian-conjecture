# 重新检查 Laurent 极阶

## G1790a　何以只保留四次与三次

在 G1788 的每一端，伸缩后的 $U$ 关于 $X$ 首一。由 [G1400a](../heights-20261222/antisym41.md)，其中 $4k$ 个根在 $X$ 中为 $O(w)$，另四个趋向 $-1$。令 $X=wx$。这 $4k$ 个因子各含 $w$，消去 $w^N$ 中相应的次幂，便得 $s$ 的极阶至多四。对 $V$ 作同样的计算，极阶至多 $p$。这里使用的是 $r_0=0$ 的根宽度。两目标都是 Laurent 多项式，以上估计在两端均成立。

取 $\mathcal P_\varepsilon(X,0)=X^{4k}(X+1)^4$ 的前两个低幂，结合 G1789b 的单项式换元可知
$$
   \deg P_\varepsilon=4k,\quad \deg B_\varepsilon=4k+1,
      \qquad \operatorname{lc} P_\varepsilon=1,\qquad
                         \operatorname{lc} B_\varepsilon=4 .
$$
同理 $Q_\varepsilon$ 为 $kp$ 次首一。由同时变号，$P_\varepsilon,T_\varepsilon$ 为偶式，$B_\varepsilon,Q_\varepsilon$ 为奇式。

## G1790b　外积的方向

由 [G1399a](../heights-20261222/contrast41.md)，在两端都有
$$
                 J_{x,s}(U,V)=\kappa s^{S-1}(1-s^{-2})^S .
$$
在负端，$R\partial_R=-s\partial_s$ 与 $(R-R^{-1})^S$ 的变号抵消，因为 $S=2c-3$ 为奇数。这个式子在最高项后一阶系数为零，正好给出所需的线性约束。
