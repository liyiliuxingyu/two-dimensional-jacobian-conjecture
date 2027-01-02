# 一般三次方程只余两个参数倍数

## G5827a　假设和结论

取 $P,Q\in\mathbb C[x]$，$m=\deg Q>3,\ 3\nmid m$，$P$ 无重根，$1\le\ell=\deg P<2m/3$。若复多项式 $X(u),Y(u)$ 使 $X$ 非常数且
$$
           t(u)=Y(u)^3-3P(X(u))Y(u)-Q(X(u))
$$
次数恰为三，则
$$
            X=R(t),\qquad (\deg X,\deg Y)=(3d,md),
                    \qquad d=\deg R\in\{1,2\}.
$$
由 [G5693](../outer-parity-20261231/cubicgraph88.md) 先得 $3\nmid d$。G5823 把参数条件送入完整相切代数，G5824 将 $\deg h\le1$ 的单变量情形限制到 $d\le3$。两个不同点用 G5825、G5826。由此总有 $d\le3$，再排除三。

## G5827b　这是哪一类推广

没有假设 $\ell$ 奇，也未使用 $Q$ 的任何特定系数或特殊水平的结点数。对 [G5426](../extra-meridians-20261231/fourmodel85.md)、[G5703](../outer-parity-20261231/eightelliptic88.md) 先前已经分别排除两个小倍数。对一般 $P,Q$，至少 $d=1$ 不能任意删去。取 $t=u^3,\ X=t,\ Y=(t+1)u+u^2$，有
$$
                 P(x)=x(x+1),\qquad Q(x)=x(x+1)^3+x^2-x .
$$
直接展开 $Y^3$，混合项合为 $3X(X+1)Y$，其余两项是 $Q(X)+X$。这里 $\ell=2,\ m=4$，$P$ 无重根，确有 $d=1$。
