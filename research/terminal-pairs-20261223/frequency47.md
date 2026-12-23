# 移动素数区间的复核

## G1859a　排除需要有理逼近以外的情形

使用 [G1826](../critical-axis-20261223/exponential46.md) 及其所列 [Tao 讲义命题 18、24](https://terrytao.wordpress.com/2015/03/30/254a-notes-8-the-hardy-littlewood-circle-method-and-vinogradovs-theorem/)。这里只用其无条件的移动频率结论及固定模数的素数定理。条件为每个固定正整数 $b$ 都有 $h\|b\alpha_h\|\to\infty$，其中双竖线为到最近整数的距离。

若 $\alpha=0$ 且 $h\alpha_h$ 有界，取极限 $L\ge1$。选整数 $j>L$，当 $Q$ 固定时要求 $Q\nmid j$。在 $x>1$ 满足 $j<Lx<j+t$ 的一个小区间中取 $P/h$ 即可。若 $\alpha=0$ 且 $h\alpha_h\to\infty$，上述移动频率条件自动满足。

当移动频率条件成立且 $Q$ 固定时，$\alpha_h/Q$ 也满足同一条件，所以 $\{P\alpha_h/Q\}$ 落在 $((1+t/4)/Q,(1+t/2)/Q)$ 的素数有正比例。它们满足所需区间和非整除要求。

## G1859b　无界的禁用模数

当 $Q\to\infty,\ h\alpha_h\to\infty$ 时，在每个固定比例区间内，$Q\mid\lfloor P\alpha_h\rfloor$ 的素数占比趋零。证明照 [G1828b](../critical-axis-20261223/movingprime46.md)，按 $h\alpha_h/Q$ 趋于无穷、趋于正有限数、趋于零三种子列分别用均匀分布、固定短邻域及无可用倍数。这里不需要 $\alpha_h$ 自身均匀分布。

若 $\alpha_h$ 的移动频率条件成立，取 $\{P\alpha_h\}\in(t/4,t/2)$ 后删去禁用素数即可。故未尽情形可取 $\alpha>0$ 和既约分数 $a/b=\alpha$，且 $h(\alpha_h-a/b)\to L\in\mathbb R$。
