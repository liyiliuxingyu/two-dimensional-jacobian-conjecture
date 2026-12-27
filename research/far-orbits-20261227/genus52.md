# 商曲面何时已有正亏格

## G2420a　再按各次分裂计算

设 $t>1$。由 [G2303](../mixed-traces-20261227/sufficient51.md)，$\delta$ 整除 $e$ 和各真分裂深度。沿一条末线 $r$ 到最后一次分裂，置最后势为 $\phi_h$，深度为 $d_h$，则 $e=d_h+\phi_h$。由 G2297 的同一行和及 (2419)，
$$
            2g_Y=\sum_{s\ne r}
                   \left(E-1-\frac{\Delta(r,s)}{\delta}\right).
$$
各项非负。若只有一次真分裂，则 $\delta=\phi_h$，各项都为零。若有多次，至少一个差阶严格小于 $d_h$，故 $g_Y>0$。特别即便商前的实际块已有正亏格，单次分裂的商仍为亏格零。

## G2420b　多次真分裂时的最小长度

若至少两次分裂，则 $t\ge4$。取头两次深度 $d_1<d_2$，沿路第一次分裂后的叶数为 $w\ge2$。由 [G2298](../mixed-traces-20261227/nestedcycles51.md)，
$$
       \phi_1-\phi_2=w(d_2-d_1)\ge2\delta,\qquad
       d_1\ge\phi_1\ge3\delta .
$$
故 $d_h\ge d_2\ge4\delta$，$E=e/\delta\ge5$。再由 G2304 有 $n\ge(1+(t-1)/2)E\ge25/2$。因此在多次分裂的情形中，G2411 所要求的 $n\ge9$ 自然满足。
