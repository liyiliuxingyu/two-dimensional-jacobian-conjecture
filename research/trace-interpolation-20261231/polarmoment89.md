# 一个只有固定数量极点的有理函数

## G5760a　使用两个已知临界水平

令 $K$ 分别为 $27/65536,\ 1660753125/4$，$D=T^2-K$。由 [G5716](../outer-parity-20261231/positivebound88.md) 可写
$$
                    F^2-K=U F_X+V F_Y .
$$
直接按 $X,Y$ 权 $3,m$ 对两个导数作除法，得到 $\operatorname{wt}U\le3m+3,\ \operatorname{wt}V\le4m$。确实主项为 $-m X^{m-1},3Y^2$，每一步只产生更低权项。置 $L=V-CU$，在 G5759 的代数中有 $LJ=D$。所以在 $\mathbb C(T)$ 上也能除以 $J$。

## G5760b　取一个特定系数

以 $\lambda$ 记基中 $X^{m-2}Y^2$ 的系数。对 $h=1$，以及 $m=5$ 时的 $h=X$，令
$$
 \mathcal R_h(T)=\lambda\left(
       \frac{h(J(B'+XC')-1)^2}{J(B-W)}\right).
$$
由 G5759，
$$
                   HD\,\mathcal R_h\in\mathbb C[T] .
$$
这里 $HD$ 次数至多 $m+1$。若 $\mathcal R_h$ 在无穷的次数严格小于 $-m-1$，则它必须恒为零。故只要独立求出非零首项并达到这个界，就能排除参数。临界值也可能是 $H$ 的根，相应的两因子均予保留。
