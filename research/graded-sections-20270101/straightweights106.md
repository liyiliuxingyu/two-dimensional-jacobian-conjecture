# 去掉对全部正轨道分子的限制

## G7148a　只保留分歧差为零

从此不再要求 $z_O=g_0$。仍取 [G7061](../paired-branches-20270101/indexdefects105.md) 的 $\Delta=0$ 和 [G7060](../paired-branches-20270101/sharpergcd105.md) 的 $g_0$。在一条正中心轨道上置
$$
    N=m_O/g_0,\qquad Z=z_O/g_0,\qquad
       f=\gcd(N,Z),\qquad b=(Sg_0 N-1)/s .
$$
由 [G7042](../paired-branches-20270101/positiveperiod105.md)，这些是正整数，$(s,Z)=(s,N)=(b,N)=1$。代表组的参数取 $w=\sigma^{-rs}$，$Y$ 如 [G7032](../paired-branches-20270101/diskspace105.md)。于是 $\rho=1+Sg_0 Z/(rs)$，$E=g_0 Z/(rs)$。

在 $\mathcal V_{1/g_0}$ 中选一个满纵次多项式。目标是使其每个代表组展开中所有 $\sigma^{-n}Y^j$ 都满足
$$
                           Zj\ge nN .
$$
该条件在 $n\le0$ 时自动成立。$n>0$ 时只可能 $n\le Z$。即使在同一全局多项式上，不同轨道的 $N,Z$ 一般也不同。

## G7148b　需消去的项恰有合适的相位

出现 $\sigma^{-n}Y^j$ 需 $n\equiv Sg_0Zj\bmod s$。所以若违反上述条件，则
$$
              Zj+sh=nN,\qquad h\in\mathbb Z_{>0}.
$$
将两侧乘 $g_0$，得到 [G7056](../paired-branches-20270101/positivejumps105.md) 在高度 $t=n/(g_0 Z)$ 的许可低项，那里使用的辅助整数是 $g_0h$。即使本组的当前最高极阶大于 $n$，也能把这项单列为较低高度上的许可位置。能否消去它还要用全局独立实现性。
