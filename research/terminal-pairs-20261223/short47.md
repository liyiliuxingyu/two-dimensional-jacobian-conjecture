# 减少一个需要检验的因子

## G1854a　新的首个非零幂和界

由 G1850 至 G1853，在 G1850 的无限参数假设下，如果 $g<m$，则公共部分不是正多边形，且有
$$
      \nu=\min\{j\ge1:S_j\ne0\},\qquad
                     \nu\mid D,\quad 2\nu\le m-g .           \tag{1854}
$$
因此 $m-g=1$ 不可能。与 [G1821b](../critical-axis-20261223/common46.md) 相比，现可删去单独列出的 $\nu=R$。$g=m$ 时没有公共部分，不在这个结论之内。

## G1854b　一般的素数充分条件

给定 $D=m+l$ 为奇数，$s<m\le2s,\ m\nmid D$。对每个 $g\mid D$ 满足 $s<g<m$，置 $h=D/g,\ R=m-g$。对每个素因子 $Q\mid h$ 和每个满足 (1854) 两个算术条件的 $\nu$，若存在互异的素数 $P$，其积大于 $R$ 且每个满足
$$
              P>h,\qquad P\nmid D,\qquad
       P\nu=vg+n<D,\quad 1\le n\le s,\quad Q\nmid v,          \tag{1854a}
$$
则 G1850 的参数集有限。

确实若无限，按 G1850 选子集，取 $Q$ 为 $(a/b)^g$ 的阶的一个素因子。按 [G1822](../critical-axis-20261223/isolate46.md)，(1850) 的第 $n$ 行在模 $P$ 时清分母后只有一项可能非零，故 $S_\nu\in P\mathbb Z[\mu_D]$。按 [G1823](../critical-axis-20261223/certificate46.md) 取代数范数得到矛盾。这次不预设素数个数是二。
