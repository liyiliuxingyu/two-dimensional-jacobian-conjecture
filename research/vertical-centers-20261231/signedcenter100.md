# 商情形的附加同余限制

## G6618a　同时翻转两个坐标

若 $m$ 偶且 $P,Q$ 固定于 [G6597](../double-origin-20261231/evenonly99.md) 的对合，再取 $\eta^a=-1$。用 [G6605](../double-origin-20261231/signlift99.md) 的换片 $(X,b)\mapsto(\eta X,-b)$。因为 $m-1$ 奇，$\eta^h=-\eta$。故
$$
                  y'=\eta^{-1}\left(y+
                       \frac{\beta(X)+\beta(\eta X)}{C X^h}\right).
$$
仍由不动点矛盾，存在 $i$ 使 $b_i\ne0,\ \eta^i\ne-1$。取最小者为 $j_\eta$，新极阶为 $h-j_\eta$。

## G6618b　合成一个本原性条件

现在把普通旋转也包进来。对于 $\eta^{2a}=1$，令 $\epsilon=\eta^a$。相应平移分子为 $\beta(X)-\epsilon\beta(\eta X)$。在指数 $i$ 不消失等价于 $\eta^{i-a}\ne1$。故必要条件为
$$
                  \gcd\big(2a,\ i-a\ \text{对全部}\ b_i\ne0\big)=1 .
$$
例如 $a=1$ 时至少要有一个偶指数。若中心参数非零常数，这一附加条件自动成立，而 $a>1$ 时普通旋转已排除只有常数的情况。

两条本原性条件仅检查旋转能否在中心图没有不动点。它们没有证明给定截断能产生所需的 $P,Q$。
