# 一条不需要八点分类的途径

## G3761a　取根的多项式部分

回到 G3728 的三片假设，暂不使用 G3730 至 G3760 的新限制。沿[G3714](../intermediate-orbits-20261229/sumdelta63.md)，有
$$
      U,V\in\mathbb C(t)[v],\quad
      \deg_v U=pB,\ \deg_v V=qB,\quad
                 [v^{pB}]U=C P_0(t)^p .
$$
选一个 $C$ 的 $p$ 次根。在 $v=\infty$ 用首项 $C^{1/p}P_0(t)v^B$ 作形式开根。记其非负幂部分为
$$
             h(t,v)=[\,U^{1/p}\,]_{\ge0,v}
                      \in\mathbb C(t)[v],\quad\deg_v h=B .
$$
这是唯一使 $\deg_v(U-h^p)<(p-1)B$ 且首项如此的多项式。依次消去从 $pB-1$ 到 $(p-1)B$ 的幂即可求出。特别 $h$ 是中间域中的有理函数，尚不知在 $Z$ 正则。

## G3761b　哪两种估计足够

若 $h$ 在 $Z$ 正则，并在固定一般 $V$、$U\to\infty$ 时满足
$$
                           |h|=O(|U|^{1/p}),
$$
则 $h$ 在完备一般 $V$ 纤维上的极点次数和至多为 $\lfloor n/p\rfloor$。确实 $Z$ 到目标有限，故纤维缺点都在 $U=\infty$，而 $U$ 的极阶总和是 $n$。

[G3666](../intermediate-orbits-20261229/smallthree63.md)三行都有 $p\le n<2p$。因此只要这个限制函数非常值，上界一就会使曲线有理，和[G3672](../intermediate-orbits-20261229/slicebudget63.md)矛盾。下文分别证明这两种估计。它们只涉及大参数和几何次数，与对 $K_*$ 的数值搜索无关。
