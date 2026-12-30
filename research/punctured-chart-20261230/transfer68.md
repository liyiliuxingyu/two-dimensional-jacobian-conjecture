# 四行筛选中的阶数重新计算

## G4069a　开根以后是下界

由 G4068 和[G4043](../conjugate-axis-20261230/puncture67.md)，
$$
                 e=(k-1)B-2\ge mR\ge mB .
$$
故 $k\ge3$，[G4045](../conjugate-axis-20261230/fixedlevels67.md)的固定层计算及[G4046](../conjugate-axis-20261230/shortlist67.md)的四行必要条件全部保留。回查 G4049 的开根参数。$\sigma=0,\tau\ne0$ 的一般点映到 $B_1$ 的一般点，因为第二张图上 $b^\iota=\epsilon\tau^{-B}$，$f^\iota=0$。而 $f^{-1}=\sigma/\tau$ 给出横向单参数。

因此 $\sigma^R x$ 为多项式，且在 $\sigma=0$ 的一般点非零。要排除中间两行，还要确认它在原点非零，只知道一般点的阶不够。

## G4069b　利用底的射影延拓

原 $x:Z\to\mathbb P^1$ 为态射。参数平面上的原点映到两补线交点，故在该点 $x=\infty$。在参数平面 $x$ 只可能沿 $\sigma=0$ 有极，其阶为 $R$。在原点附近 $1/x$ 为正则函数，零除子为 $R$ 倍 $\sigma=0$，因而是 $\sigma^R$ 乘局部单位。由此 $\sigma^R x$ 在原点也为单位。

重新计算 $\omega$ 的系数得
$$
                    2B-2\le e-mR\le e-mB .
$$
两行 $k=3$ 仍矛盾。此处不能把 $R\ge B$ 当作 $\sigma^B x$ 正则的理由，必须先取真实极阶。
