# 取模的对象是已固定的行列式

## G7533a　明确系数所在的环

记 $\mathcal O=\mathbb Z_{(19)}[\xi]\subset\mathcal K$，其中 $\mathbb Z_{(19)}$ 只允许与十九互素的分母。[G7500](solvequad111.md) 的 $\eta$ 及全部 $g_i$ 在该环内。$f$ 还可由 $f^2\equiv g^3\bmod t^9$ 逐项求得，每步只除以二。所以 [G7532](fixedrows111.md) 的 $\mathcal A,r_0,r_1$ 各项都在 $\mathcal O$。

由于 $4^2+3=19$，有环同态 $\pi:\mathcal O\to\mathbb F_{19}$ 将 $\xi$ 送到四。也可以把 $\xi$ 送到十五。对 $\pi$，按次数从低到高，
$$
 \begin{aligned}
        \pi(g)&=(1,1,17,14,9,14),\\
        \pi(f)&=(1,11,14,4,2,8,17,9,13),\qquad \pi(C)=11 .
 \end{aligned}
$$

## G7533b　足够的判别

若 $\det\pi(\mathcal A)\ne0$，则 $\det\mathcal A$ 在 $\mathcal O$ 中非零，因而在 $\mathcal K$ 及复数域中也非零。下一层还需对 $\det\mathcal A$ 求逆。可把 $\pi$ 延伸到 $\mathcal O[1/\det\mathcal A]$，因为分母的像已非零。

这个推论不要求给未知复数 $b$ 指定余数。计算的是参数多项式的常数列和斜率列，只对它们的数域系数使用同态。
